import com.mojang.authlib.GameProfile;
import java.nio.file.*;
import java.util.*;
import net.minecraft.SharedConstants;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTestServer;
import net.minecraft.network.Connection;
import net.minecraft.network.PacketListener;
import net.minecraft.network.ProtocolInfo;
import net.minecraft.network.protocol.*;
import net.minecraft.network.protocol.game.*;
import net.minecraft.resources.Identifier;
import net.minecraft.server.Bootstrap;
import net.minecraft.server.level.*;
import net.minecraft.server.network.*;
import net.minecraft.server.packs.repository.ServerPacksSource;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.storage.LevelStorageSource;
import net.minecraft.world.phys.Vec3;

public class Check {
    static GameTestServer server;
    static ServerLevel world;
    record Ride(String key, Vec3 pad, Vec3 exit, int length, List<ChunkPos> chunks) {}
    static final Map<ServerPlayer, Local> connections = new HashMap<>();

    static class Local extends Connection {
        int teleports, rotations, stops;
        List<String> sounds = new ArrayList<>();
        List<String> texts = new ArrayList<>();
        Local() {
            super(PacketFlow.SERVERBOUND);
        }
        void record(Packet<?> p) {
            if (p instanceof ClientboundPlayerPositionPacket)
                teleports++;
            if (p instanceof ClientboundSoundPacket a
                && a.getSound().value().location().getNamespace().equals("westlight"))
                sounds.add(a.getSound().value().location().getPath());
            if (p instanceof ClientboundStopSoundPacket)
                stops++;
            if (p instanceof ClientboundSystemChatPacket a)
                texts.add(a.content().getString());
            if (p instanceof ClientboundPlayerRotationPacket)
                rotations++;
        }
        public <T extends PacketListener> void setupInboundProtocol(ProtocolInfo<T> i, T l) {}
        public void setupOutboundProtocol(ProtocolInfo<?> i) {}
        public void send(Packet<?> p) {
            record
            (p);
        }
        public void send(Packet<?> p, io.netty.channel.ChannelFutureListener l) {
            record
            (p);
        }
        public void send(Packet<?> p, io.netty.channel.ChannelFutureListener l, boolean b) {
            record
            (p);
        }
        public void flushChannel() {}
        public boolean isMemoryConnection() {
            return true;
        }
        public boolean isConnected() {
            return true;
        }
    }

    static void require(boolean condition, String message) {
        if (!condition)
            throw new AssertionError(message);
    }

    static ServerPlayer player(String name) {
        var profile = new GameProfile(UUID.randomUUID(), name);
        var p = new ServerPlayer(server, world, profile, ClientInformation.createDefault());
        var connection = new Local();
        server.getPlayerList().placeNewPlayer(
            connection, p, CommonListenerCookie.createInitial(profile, false));
        p.setGameMode(GameType.SURVIVAL);
        connections.put(p, connection);
        return p;
    }

    static void tick() throws Exception {
        server.getFunctions().tick();
        world.tick(() -> true);
        server.managedBlock(() -> server.getPendingTasksCount() == 0);
        while (world.getChunkSource().pollTask()) {
        }
    }

    static void ticks(int n) throws Exception {
        for (int i = 0; i < n; i++) {
            tick();
            if (i % 16 == 0)
                Thread.sleep(1);
        }
    }

    static void cmd(String command) {
        server.getCommands().performPrefixedCommand(server.createCommandSourceStack(), command);
    }

    static void place(ServerPlayer player, Vec3 pos, double xoff) {
        player.teleportTo(pos.x + xoff, pos.y, pos.z);
    }

    static void load(Ride ride, boolean add) throws Exception {
        for (var ch : ride.chunks()) {
            world.setChunkForced(ch.x(), ch.z(), add);
            if (add)
                world.getChunk(ch.x(), ch.z());
        }
        if (add) {
            for (int i = 0; i < 100; i++) {
                ticks(1);
                if (i >= 10
                    && ride.chunks().stream().allMatch(
                        ch -> world.isPositionTickingWithEntitiesLoaded(ch.pack())))
                    break;
                Thread.sleep(4);
            }
            require(
                ride.chunks().stream().allMatch(ch -> world.isPositionTickingWithEntitiesLoaded(ch.pack())),
                ride.key() + " chunks not ready");
        }
    }

    static void board(Ride ride, ServerPlayer p, ServerPlayer q) throws Exception {
        require(world.getBlockState(BlockPos.containing(ride.pad()).below())
                    .is(net.minecraft.world.level.block.Blocks.GOLD_BLOCK),
            ride.key() + " boarding pad");
        place(p, ride.pad(), 0);
        place(q, ride.pad(), .35);
        for (int i = 0; i < 42 && !(p.isPassenger() && q.isPassenger()); i++) ticks(1);
        require(p.isPassenger() && q.isPassenger() && p.getVehicle() != q.getVehicle(),
            ride.key() + " two seats");
    }

    static void verifyExit(Ride ride, ServerPlayer p) {
        require(!p.isPassenger() && p.position().distanceTo(ride.exit()) < .25,
            ride.key() + " return " + p.position() + " expected " + ride.exit());
    }

    static Vec3 anchor(Entity vehicle, ServerPlayer p) {
        return vehicle.getPassengerRidingPosition(p).subtract(p.getVehicleAttachmentPoint(vehicle));
    }

    static void verifyRider(Ride ride, ServerPlayer p, Vec3 lastAnchor) {
        require(p.isPassenger(), ride.key() + " unexpectedly lost passenger");
        var vehicle = p.getVehicle();
        require(vehicle.entityTags().contains("ebv_" + ride.key()), ride.key() + " wrong vehicle");
        var anchor = anchor(vehicle, p);
        require(Math.min(p.position().distanceTo(anchor), p.position().distanceTo(lastAnchor)) < 2.5,
            ride.key() + " unexpected passenger anchor: " + p.position() + " vs " + anchor + " or "
                + lastAnchor + " active="
                + world.isPositionTickingWithEntitiesLoaded(ChunkPos.pack(vehicle.blockPosition())));
    }

    static void checkCycle(Ride ride, ServerPlayer p, ServerPlayer q) throws Exception {
        load(ride, true);
        board(ride, p, q);
        var connection = connections.get(p);
        var otherConnection = connections.get(q);
        int posBefore = connection.teleports, yawBefore = connection.rotations,
            otherBefore = otherConnection.teleports;
        double travel = 0, minGap = 999, maxTurn = 0;
        int frames = 0;
        var vehicle = p.getVehicle();
        var before = p.position();
        float yaw = vehicle.getYRot();
        boolean early = false;
        for (int t = 0; t < ride.length() * 2 + 12 && p.isPassenger(); t++) {
            if (ride.key().equals("buzz")) {
                int[][] spots = {{4293, 49, 5355, 15, 48}, {4270, 53, 5339, 67, 112},
                    {4259, 52, 5365, 119, 158}, {4266, 54, 5391, 170, 211}, {4283, 50, 5399, 223, 258},
                    {4293, 52, 5378, 270, 305}};
                var sb = world.getScoreboard();
                var frame = sb.getPlayerScoreInfo(net.minecraft.world.scores.ScoreHolder.forNameOnly("#buzz"),
                                  sb.getObjective("ebTimer"))
                                .value();
                for (int[] r : spots)
                    if (frame >= r[3] && frame <= r[4]) {
                        var d = new Vec3(r[0] + .5, r[1], r[2] + .5).subtract(p.getEyePosition());
                        p.setYRot((float) Math.toDegrees(Math.atan2(-d.x, d.z)));
                        p.setXRot((float) Math.toDegrees(Math.atan2(-d.y, d.horizontalDistance())));
                    }
                q.setXRot(89);
            }
            var pAnchor = anchor(vehicle, p);
            var qAnchor = early ? Vec3.ZERO : anchor(q.getVehicle(), q);
            ticks(1);
            if (!p.isPassenger())
                break;
            verifyRider(ride, p, pAnchor);
            if (!early) {
                verifyRider(ride, q, qAnchor);
                minGap = Math.min(minGap, p.position().distanceTo(q.position()));
                if (t == 61) {
                    require(otherConnection.teleports == otherBefore,
                        ride.key() + " passenger two was teleported during motion");
                    q.stopRiding();
                    ticks(4);
                    verifyExit(ride, q);
                    early = true;
                }
            }
            double diff = p.position().distanceTo(before);
            if (diff > .0001) {
                travel += diff;
                frames++;
            }
            maxTurn =
                Math.max(maxTurn, Math.abs(net.minecraft.util.Mth.wrapDegrees(vehicle.getYRot() - yaw)));
            yaw = vehicle.getYRot();
            before = p.position();
            require(connection.teleports == posBefore && connection.rotations == yawBefore,
                ride.key() + " forced mid-ride passenger packet");
        }
        verifyExit(ride, p);
        ticks(8);
        require(connection.sounds.contains(ride.key()) && otherConnection.sounds.contains(ride.key()),
            "missing music " + ride.key() + connection.sounds);
        require(score(p, "wlSong") <= 8 && score(q, "wlSong") <= 8, "ride audio still active");
        if (ride.key().equals("buzz")) {
            System.out.println("PHOTOS " + score(p, "wlStars") + "/" + score(q, "wlStars"));
            require(score(p, "wlBest") == 6 && score(q, "wlStars") == 0, "photo count");
        }
        require(early && travel >= 5 && frames >= ride.length() * .75 && minGap >= 1.5,
            ride.key() + " motion/seats " + travel + " " + frames + " " + minGap);
        if (ride.key().equals("rex"))
            require(maxTurn < 1, ride.key() + " switched facing " + maxTurn);
        if (Set.of("cups", "roundup").contains(ride.key()))
            require(maxTurn < 26, ride.key() + " unstable orbit heading " + maxTurn);
        System.out.printf(Locale.ROOT, "PASS %s path=%.1f frames=%d gap=%.2f yawStep=%.2f%n", ride.key(),
            travel, frames, minGap, maxTurn);
        load(ride, false);
    }

    static Ride parse(String line) {
        var p = line.split(" ");
        var coords = new ArrayList<ChunkPos>();
        for (int i = 8; i < p.length; i++) {
            var parts = p[i].split(",");
            coords.add(new ChunkPos(Integer.parseInt(parts[0]), Integer.parseInt(parts[1])));
        }
        return new Ride(p[0],
            new Vec3(Double.parseDouble(p[1]), Double.parseDouble(p[2]), Double.parseDouble(p[3])),
            new Vec3(Double.parseDouble(p[4]), Double.parseDouble(p[5]), Double.parseDouble(p[6])),
            Integer.parseInt(p[7]), coords);
    }

    static void run() throws Exception {
        SharedConstants.tryDetectVersion();
        Bootstrap.bootStrap();
        Bootstrap.validate();
        net.fabricmc.loader.impl.game.minecraft.Hooks.startServer(new java.io.File("."), null);
        net.minecraft.core.registries.BuiltInRegistries.bootStrap();
        Class.forName("net.fabricmc.fabric.impl.registry.sync.trackers.vanilla.BlockInitTracker")
            .getMethod("postFreeze")
            .invoke(null);
        require(Files.isRegularFile(Path.of("testgame/EASTBAY_TEST_ONLY")), "Run in a scratch copy");
        var storage = LevelStorageSource.createDefault(Path.of(".")).validateAndCreateAccess("testgame");
        server = GameTestServer.create(Thread.currentThread(), storage,
            ServerPacksSource.createPackRepository(storage), Optional.empty(), false, 1);
        var init = GameTestServer.class.getDeclaredMethod("initServer");
        init.setAccessible(true);
        init.invoke(server);
        world = server.overworld();
        var rides = Files.readAllLines(Path.of("rides.txt")).stream().map(Check::parse).toList();
        require(rides.size() == 18, "ride list");
        var p = player("MotionTestOne");
        var q = player("MotionTestTwo");

        ticks(12);
        System.out.println("PACKS " + server.getPackRepository().getSelectedIds());
        System.out.println(
            "FUNCTIONS " + server.getFunctions().get(Identifier.parse("westlight:world")).isPresent());
        require(server.getFunctions().get(Identifier.parse("westlight:world")).isPresent(),
            "westlight not loaded");
        p.connection.handleAcceptPlayerLoad(new ServerboundPlayerLoadedPacket());
        q.connection.handleAcceptPlayerLoad(new ServerboundPlayerLoadedPacket());
        checkGuests(p, q);
        extra(p, q);
        for (Ride ride : rides) checkCycle(ride, p, q);
        System.out.println("PASS 18 full cycles, two seats and early exit");
    }
    static int score(ServerPlayer p, String key) {
        var sb = world.getScoreboard();
        var value = sb.getPlayerScoreInfo(p, sb.getObjective(key));
        return value == null ? 0 : value.value();
    }
    static Ride point(int x, int z, int r) {
        List<ChunkPos> chunks = new ArrayList<>();
        for (int a = (x - r) >> 4; a <= ((x + r) >> 4); a++)
            for (int b = (z - r) >> 4; b <= ((z + r) >> 4); b++) chunks.add(new ChunkPos(a, b));
        return new Ride("test", Vec3.ZERO, Vec3.ZERO, 0, chunks);
    }
    static List<Entity> find(String tag) {
        List<Entity> found = new ArrayList<>();
        for (Entity e : world.getAllEntities())
            if (e.entityTags().contains(tag) && !e.isRemoved())
                found.add(e);
        return found;
    }
    static void checkGuests(ServerPlayer p, ServerPlayer q) throws Exception {
        int count = 0;
        for (String row : Files.readAllLines(Path.of("cast.txt"))) {
            var data = row.split(" ");
            var tag = "wl_" + data[0];
            int x = Integer.parseInt(data[1]), z = Integer.parseInt(data[2]);
            var box = point(x, z, 22);
            load(box, true);
            p.teleportTo(x + .5, 80, z + .5);
            q.teleportTo(x + .9, 80, z + .5);
            ticks(20);
            var found = find(tag);
            require(found.size() == 2,
                tag + " count " + found + " pos " + p.position() + " music=" + score(p, "wlSong"));
            var target =
                found.stream().filter(e -> e.entityTags().contains("wl_touch")).findFirst().orElseThrow();
            require(world.noCollision(p), "obstacle " + tag);
            require(p.isWithinEntityInteractionRange(target, 0), "reach " + tag);
            p.connection.handleInteract(new ServerboundInteractPacket(
                target.getId(), net.minecraft.world.InteractionHand.MAIN_HAND, new Vec3(0, 1, 0), false));
            ticks(3);
            require(score(p, "wlBook") == ++count,
                tag + " book " + score(p, "wlBook") + " tag " + p.entityTags());
            require(score(q, "wlBook") == count - 1, tag + " shared book");
            q.connection.handleInteract(new ServerboundInteractPacket(
                target.getId(), net.minecraft.world.InteractionHand.MAIN_HAND, new Vec3(0, 1, 0), false));
            ticks(37);
            p.connection.handleInteract(new ServerboundInteractPacket(
                target.getId(), net.minecraft.world.InteractionHand.MAIN_HAND, new Vec3(0, 1, 0), false));
            ticks(36);
            require(score(p, "wlBook") == count && score(q, "wlBook") == count, "duplicates " + tag);
            require(find(tag).size() == 2, "duplicate actors " + tag);
            System.out.println("GUEST " + tag + " PASS " + count + " music=" + score(p, "wlSong"));
            load(box, false);
        }
        require(count == 18, "cast list");
        System.out.println("PASS two independent collections");
    }
    static void walk(ServerPlayer p, int x, int z, int x1, int z1) {
        p.snapTo(x + .5, 80.001, z + .5);
        p.setOnGround(true);
        int steps = (int) Math.ceil(Math.hypot(x1 - x, z1 - z) * 6);
        for (int i = 0; i < steps; i++) {
            p.move(net.minecraft.world.entity.MoverType.SELF,
                new Vec3((double) (x1 - x) / steps, -.53, (double) (z1 - z) / steps));
            require(p.getY() > 79.99 && p.getY() < 80.1, "step " + p.position());
        }
        require(p.blockPosition().equals(new BlockPos(x1, 80, z1)),
            "walk to " + x1 + "," + z1 + " got " + p.position());
    }
    static void extra(ServerPlayer p, ServerPlayer q) throws Exception {
        var c = connections.get(p);
        int indoorCells = 0;
        for (int[] center : new int[][] {{4180, 4652}, {4278, 5369}}) {
            var region = point(center[0], center[1], 51);
            load(region, true);
            p.teleportTo(center[0] + .5, 53, center[1] + .5);
            ticks(145);
            int count = 0;
            for (String row : Files.readAllLines(Path.of("indoor.txt"))) {
                var d = row.split(" ");
                int u = Integer.parseInt(d[0]), h = Integer.parseInt(d[1]), v = Integer.parseInt(d[2]);
                if (Math.abs(u - center[0]) > 32 || Math.abs(v - center[1]) > 41)
                    continue;
                var pos = new BlockPos(u, h, v);
                var state = world.getBlockState(pos);
                require(state.getBlock().toString().equals("Block{minecraft:" + d[3] + "}"),
                    "indoor " + pos + " " + state + " expected " + d[3]);
                count++;
            }
            if (center[0] == 4278)
                require(find("wlSky").size() == 12, "sky panel count " + find("wlSky").size());
            indoorCells += count;
            System.out.println("PASS containment " + center[0] + " cells=" + count);
            load(region, false);
        }
        require(indoorCells == 2542, "indoor coverage " + indoorCells);
        for (int section = 1; section <= 4; section++) {
            cmd("scoreboard players set MotionTestOne ebGuide " + section);
            ticks(5);
        }
        String chat = String.join(" ", c.texts);
        require(chat.contains("4537 / 5045") && chat.contains("4275 / 5039") && chat.contains("星际挑战")
                && chat.contains("杏花公主") && !chat.contains("6874 / 4697"),
            "guide " + chat.substring(Math.max(0, chat.length() - 260)));
        cmd("scoreboard players set MotionTestOne wlMusic 1");
        ticks(8);
        require(
            p.entityTags().contains("wlQuiet") && score(p, "wlSong") == 0 && score(q, "wlSong") > 0, "mute");
        cmd("scoreboard players set MotionTestOne wlMusic 1");
        ticks(8);
        require(!p.entityTags().contains("wlQuiet") && score(p, "wlSong") > 0 && c.stops > 0, "resume");
        System.out.println("PASS guide four pages, music toggle, cues " + c.sounds);
        var blocks = Files.readAllLines(Path.of("blocks.txt"));
        require(blocks.size() == 2547, "surface coverage");
        var groups = new TreeMap<String, List<String[]>>();
        for (var line : blocks) {
            var row = line.split(" ");
            String key = (Integer.parseInt(row[0]) >> 4) + "," + (Integer.parseInt(row[2]) >> 4);
            groups.computeIfAbsent(key, it -> new ArrayList<>()).add(row);
        }
        for (var items : groups.values()) {
            int x = Integer.parseInt(items.getFirst()[0]), z = Integer.parseInt(items.getFirst()[2]);
            var box = point(x, z, 17);
            load(box, true);
            p.teleportTo(x + .5, 85, z + .5);
            ticks(42);
            for (var row : items) {
                var pos = new BlockPos(
                    Integer.parseInt(row[0]), Integer.parseInt(row[1]), Integer.parseInt(row[2]));
                var state = world.getBlockState(pos);
                require(state.getBlock().toString().equals("Block{minecraft:" + row[3] + "}"),
                    "tile " + pos + " " + state + " expected " + row[3]);
            }
            load(box, false);
        }
        System.out.println("PASS installed " + blocks.size() + " changes in " + groups.size() + " chunks");
        for (int[] route : new int[][] {{4541, 5039, 4421, 5039}, {4288, 5039, 4211, 5039},
                 {4208, 5039, 4179, 5039}, {4181, 5044, 4203, 5044}, {4181, 5044, 4181, 5047},
                 {4190, 5044, 4190, 5048}, {4194, 5044, 4194, 5048}, {4203, 5044, 4203, 5047},
                 {4107, 4948, 4107, 4963}, {4161, 4995, 4166, 4995}, {4165, 4918, 4167, 4918}}) {
            int x = (route[0] + route[2]) / 2, z = (route[1] + route[3]) / 2;
            var box = point(x, z, 12 + Math.abs(route[0] - route[2]) / 2);
            load(box, true);
            walk(p, route[0], route[1], route[2], route[3]);
            walk(p, route[2], route[3], route[0], route[1]);
            load(box, false);
        }
        System.out.println("PASS bidirectional survival walking on 11 routes");
        int j = 0;
        for (int[] stage : new int[][] {{4275, 5039}, {4214, 5189}, {4293, 5306}, {4157, 5414}, {3917, 5146},
                 {3991, 4849}, {4311, 4601}, {4487, 5136}}) {
            int x = stage[0], z = stage[1];
            var zone = point(x, z, 32);
            load(zone, true);
            p.teleportTo(x + .5, 80, z + .5);
            ticks(35);
            require(score(p, "wlSong") == 27 + j, "stage " + j + " song " + score(p, "wlSong"));
            p.teleportTo(x + 4.5, 80, z + .5);
            ticks(350);
            require(score(p, "wlSong") <= 8, "stage end " + j);
            j++;
            load(zone, false);
        }
        System.out.println("PASS 8 shows and music transitions");
        var start = point(4397, 5309, 52);
        load(start, true);
        p.teleportTo(4397.5, 80, 5309.5);
        ticks(18);
        p.teleportTo(4394.5, 80, 5309.5);
        ticks(123);
        require(find("wlFloat").size() == 2 && find("ebFloat").size() == 1,
            "float count " + find("wlFloat").size());
        require(c.sounds.contains("parade"), "parade audio");
        cmd("function eastbay:parade/end");
        ticks(12);
        require(find("wlFloat").isEmpty() && find("ebFloat").isEmpty(), "parade cleanup");
        load(start, false);
        System.out.println("PASS three parade floats, music and cleanup");
    }
    public static void main(String[] args) {
        try {
            run();
            System.exit(0);
        } catch (Throwable t) {
            t.printStackTrace();
            System.exit(1);
        }
    }
}
