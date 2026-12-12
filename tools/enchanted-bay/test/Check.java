import java.nio.file.*;
import java.util.*;
import net.minecraft.SharedConstants;
import net.minecraft.server.Bootstrap;
import net.minecraft.gametest.framework.GameTestServer;
import net.minecraft.server.level.*;
import net.minecraft.server.network.*;
import net.minecraft.world.level.storage.LevelStorageSource;
import net.minecraft.server.packs.repository.ServerPacksSource;
import net.minecraft.core.BlockPos;
import net.minecraft.resources.Identifier;
import net.minecraft.world.level.GameType;
import net.minecraft.network.Connection;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.ProtocolInfo;
import net.minecraft.network.PacketListener;
import com.mojang.authlib.GameProfile;
public class Check {
 static GameTestServer server;
 static ServerLevel world;
 static class Local extends Connection {
    Local(){super(PacketFlow.SERVERBOUND);}
    public <T extends PacketListener> void setupInboundProtocol(ProtocolInfo<T> i,T l){}
    public void setupOutboundProtocol(ProtocolInfo<?> i){}
    public void send(Packet<?> p){}
    public void send(Packet<?> p,io.netty.channel.ChannelFutureListener l){}
    public void send(Packet<?> p,io.netty.channel.ChannelFutureListener l,boolean b){}
    public void flushChannel(){}
    public boolean isMemoryConnection(){return true;}
    public boolean isConnected(){return true;}
 }
 static ServerPlayer add(String name){
    var profile=new GameProfile(UUID.randomUUID(),name);
    var p=new ServerPlayer(server,world,profile,ClientInformation.createDefault());
    server.getPlayerList().placeNewPlayer(new Local(),p,CommonListenerCookie.createInitial(profile,false));
    p.setGameMode(GameType.SURVIVAL);
    return p;
 }
 static void fun(String key){
    var f=server.getFunctions();
    f.execute(f.get(Identifier.parse("eastbay:"+key)).orElseThrow(),server.createCommandSourceStack().withLevel(world).withSuppressedOutput());
 }
 static void verify(boolean ok,String what){
    if(!ok)throw new AssertionError(what);
 }
 static void ticks(int n)throws Exception{
    for(int t=0;t<n;t++){
      world.tick(()->true);
      server.managedBlock(()->server.getPendingTasksCount()==0);while(world.getChunkSource().pollTask()){}
      if(t%4==0)Thread.sleep(1);
    }
 }
 static void load(int x,int z,int radius)throws Exception{
    for(int a=(x-radius)>>4;a<=(x+radius)>>4;a++)
     for(int b=(z-radius)>>4;b<=(z+radius)>>4;b++){world.setChunkForced(a,b,true);world.getChunk(a,b);}
    for(int t=0;t<8;t++){ticks(2);Thread.sleep(18);}
 }
 static void walk(ServerPlayer p,int x,int z,int a,int b,int goal){
    p.snapTo(6880+x+.5,80.001,4352+z+.5);p.setOnGround(true);
    int steps=(int)(Math.hypot(a-x,b-z)*6);
    for(int i=0;i<steps;i++){
      p.move(net.minecraft.world.entity.MoverType.SELF,new net.minecraft.world.phys.Vec3((double)(a-x)/steps,-.53,(double)(b-z)/steps));
    }
    verify(p.blockPosition().equals(new BlockPos(6880+a,80+goal,4352+b)),"WALK from "+x+","+z+" to "+a+","+b+" got "+p.position());
 }
 static void checks(ServerPlayer p,ServerPlayer q)throws Exception{
    int[][] hosts={{-6,345},{25,155},{-359,-67},{-188,-209},{55,-23},{189,-238},{305,44},{197,328}};
    int count=0;
    for(var h:hosts){
      int x=h[0]+6880,z=h[1]+4352;
      p.teleportTo(x+.5,80,z+1.5);
      load(x,z,21);ticks(100);
      var sb=world.getScoreboard();var value=sb.getPlayerScoreInfo(p,sb.getObjective("ebBook"));
      int now=value==null?0:value.value();
      boolean waved=false;
      for(var e:world.getAllEntities())if(e.entityTags().contains("ebWaving")&&e.distanceTo(p)<5)waved=true;
      System.out.println("HOST "+now+" "+waved+" "+p.position());
      verify(now==++count&&waved,"host "+count);
    }
    load(6880,4720,45);
    walk(p,0,407,0,344,0);
    load(6931,4492,30);
    for(int z:new int[]{137,143})walk(p,31,z,66,z,0);
    System.out.println("ZODIAC OK");
    load(6880,4352,32);
    walk(p,0,30,0,-27,0);
    for(int d:new int[]{-1,1}){
      walk(p,d*18,8,d*18,-11,8);
      for(int i=0;i<6;i++){
        int z=244+i*18;
        load(6880+26*d,4352+z,12);
        walk(p,12*d,z,26*d,z,0);
        walk(p,34*d,z-6,34*d,z+5,5);
      }
    }
    System.out.println("WALK gate castle shops stairs OK");
    load(7205,4616,40);
    walk(p,290,264,361,264,0);
    walk(p,361,264,290,264,0);
    load(7193,4447,14);
    walk(p,308,95,321,95,2);
    p.setOnGround(true);
    for(int i=0;i<78;i++)p.move(net.minecraft.world.entity.MoverType.SELF,new net.minecraft.world.phys.Vec3(-1./6,-.53,0));
    verify(p.blockPosition().equals(new BlockPos(7188,80,4447)),"descending ship "+p.position());
    System.out.println("BRIDGE SHIP OK");
    for(int[] h:new int[][]{{-265,55},{-133,-148},{212,-170},{357,151},{149,307}}){
      int x=h[0]+6880,z=h[1]+4352;
      load(x,z,7);
      var door=new BlockPos(x,80,z+4);
      var state=world.getBlockState(door);
      verify(state.getBlock() instanceof net.minecraft.world.level.block.DoorBlock,"door");
      for(int sign:new int[]{-1,0,1}) {
         p.snapTo(x+.5+sign*.85,80,z+6.25);
         p.setOnGround(true);
         for(int t=0;t<20;t++)p.move(net.minecraft.world.entity.MoverType.SELF,new net.minecraft.world.phys.Vec3(-sign*.041,-.1,-.14));
         verify(p.getZ()>z+4,"bypassed closed door");
      }
      for(int i=0;i<4;i++){
         p.snapTo(x+.5,80,z+(i==0||i==3?5.5:2.5));
         var side=(i==0||i==3)?net.minecraft.core.Direction.SOUTH:net.minecraft.core.Direction.NORTH;
         world.getBlockState(door).useWithoutItem(world,p,new net.minecraft.world.phys.BlockHitResult(net.minecraft.world.phys.Vec3.atCenterOf(door),side,door,false));
         for(var k:List.of(door,door.above()))verify(world.getBlockState(k).getValue(net.minecraft.world.level.block.DoorBlock.OPEN)==(i%2==0),"door halves");
         if(i==0)walk(p,h[0],h[1]+6,h[0],h[1]-1,0);
         if(i==2)walk(p,h[0],h[1]-1,h[0],h[1]+6,0);
      }
      verify(world.getBlockState(new BlockPos(x,80,z-3)).getBlock().toString().contains("toilet"),"missing toilet");
      verify(world.getBlockState(new BlockPos(x+3,80,z+1)).getBlock().toString().contains("washbasin"),"missing basin");
    }
    System.out.println("DOORS 5 OK");
    for(int[] h:new int[][]{{225,-222},{387,-12},{391,398},{-63,-228},{125,-258},{-330,86}}){
       int x=h[0]+6880,z=h[1]+4352;
       load(x,z+9,18);
       p.teleportTo(x+.5,80,z-4.5);ticks(48);
       verify(p.blockPosition().equals(new BlockPos(x,42,z+24)),"in "+p.position());
       p.teleportTo(x+8.5,42,z+24.5);ticks(48);
       verify(p.blockPosition().equals(new BlockPos(x+1,80,z+6)),"out "+p.position());
    }
    System.out.println("PORTALS 12 OK");
    load(6956,4309,20);
    for(int[] h:new int[][]{{64,-53},{82,-44},{73,-32},{91,-56}}){
      p.teleportTo(6880.5+h[0],80,4352.5+h[1]);ticks(5);
      var sb=world.getScoreboard();var score=sb.getPlayerScoreInfo(p,sb.getObjective("ebMaze"));
      verify(score!=null&&score.value()==(h[0]==64?1:h[0]==82?2:h[0]==73?3:0),"maze "+h[0]);
    }
    System.out.println("MAZE OK");
    load(6610,4550,28);
    p.teleportTo(6610.5,80,4557.5);ticks(26);
    boolean floatSeen=false;
    for(var e:world.getAllEntities())if(e.entityTags().contains("ebFloat"))floatSeen=true;
    verify(floatSeen,"missing float");
    p.teleportTo(6880.5,80,4360.5);ticks(30);
    for(var e:world.getAllEntities())verify(!e.entityTags().contains("ebFloat"),"orphan float");
    System.out.println("PARADE OK");
    int j=0;
    for (int[] spot:new int[][]{{0,82,0},{-150,21,14},{-267,100,11},{-375,-36,15},{-107,-276,15},{190,-202,10},{438,118,14},{-97,294,17}}) {
        int x=6880+spot[0],z=4352+spot[1];
        load(x,z,22);
        p.teleportTo(x+.5,80,z+1.5);
        ticks(29);
        var sb=world.getScoreboard();
        var timer=sb.getPlayerScoreInfo(net.minecraft.world.scores.ScoreHolder.forNameOnly("#show"+j),sb.getObjective("ebTimer"));
        verify(timer!=null && timer.value()>0,"show start "+j);
        if(j!=0) {
          boolean found=false;
          for(var e:world.getAllEntities())if(e.entityTags().contains("ebLead"+j)&&Math.abs(e.getX()-x-.5)>1)found=true;
          verify(found,"show motion "+j);
        }
        p.teleportTo(x+.5,80,z+4.5);
        ticks(360);
        verify(timer.value()==0,"show reset "+j);
        if(j!=0) {
          boolean reset=false;
          for(var e:world.getAllEntities())if(e.entityTags().contains("ebLead"+j)&&Math.abs(e.getX()-x-.5)<.01)reset=true;
          verify(reset,"show rest "+j);
        }
        System.out.println("SHOW "+j+" OK");j++;
    }
    load(6880,4759,12);
    var commands=server.getCommands();
    commands.performPrefixedCommand(p.createCommandSourceStack(),"trigger ebGuide");
    ticks(6);
    commands.performPrefixedCommand(p.createCommandSourceStack(),"trigger ebPark");
    ticks(6);
    verify(p.blockPosition().equals(new BlockPos(6880,80,4759)),"enter "+p.position());
    load(5281,4824,12);
    commands.performPrefixedCommand(p.createCommandSourceStack(),"trigger ebPark set 2");
    ticks(6);
    verify(p.blockPosition().equals(new BlockPos(5281,69,4824)),"home "+p.position());
    verify(!world.getBlockState(p.blockPosition().below()).isAir(),"no city floor");
    System.out.println("TRANSIT OK");


 }


 static void run() throws Exception {
    SharedConstants.tryDetectVersion();Bootstrap.bootStrap();Bootstrap.validate();net.fabricmc.loader.impl.game.minecraft.Hooks.startServer(new java.io.File("."),null);net.minecraft.core.registries.BuiltInRegistries.bootStrap();Class.forName("net.fabricmc.fabric.impl.registry.sync.trackers.vanilla.BlockInitTracker").getMethod("postFreeze").invoke(null);
    System.out.println("EAST NINA "+net.minecraft.core.registries.BuiltInRegistries.BLOCK.containsKey(Identifier.parse("nina_mc_mod:toilet")));
    verify(Files.exists(Path.of("testgame","EASTBAY_TEST_ONLY")), "Use a disposable test copy");
    var storage=LevelStorageSource.createDefault(Path.of(".")).validateAndCreateAccess("testgame");
    server=GameTestServer.create(Thread.currentThread(),storage,ServerPacksSource.createPackRepository(storage),Optional.empty(),false,1);
    var m=GameTestServer.class.getDeclaredMethod("initServer");m.setAccessible(true);m.invoke(server);
    world=server.overworld();
    if (Boolean.getBoolean("checkBeds")) {
        var type=Class.forName("com.ninamc.HospitalBeds").getDeclaredField("LOCATIONS");
        type.setAccessible(true);
        var target=Class.forName("net.fabricmc.fabric.api.attachment.v1.AttachmentTarget");
        var attach=Class.forName("net.fabricmc.fabric.api.attachment.v1.AttachmentType");
        var beds=(List<?>)target.getMethod("getAttached",attach).invoke(world,type.get(null));
        verify(beds!=null && beds.size()==14,"hospital locations");
        var head=beds.getFirst().getClass().getDeclaredMethod("head");
        head.setAccessible(true);
        var expected=new HashSet<BlockPos>();
        for(int z:new int[]{4879,4882,4886,4888,4910,4912,4917,4920})expected.add(new BlockPos(5403,70,z));
        for(int z:new int[]{4879,4882,4886,4888})expected.add(new BlockPos(5403,76,z));
        for(int z:new int[]{4879,4887})expected.add(new BlockPos(5404,64,z));
        for(var bed:beds)verify(expected.remove(head.invoke(bed)),"unexpected bed");
        verify(expected.isEmpty(),"lost bed");
        System.out.println("HOSPITAL 14 OK");
    }

    int count=0;
    for(var f:server.getFunctions().getFunctionNames()) if(f.getNamespace().equals("eastbay")) count++;
    System.out.println("EASTBAY LOADED "+count);
    if(count<5400)throw new AssertionError();
    fun("load");
    var p=add("EastOne");var q=add("EastTwo");
    System.out.println("GROUND "+world.getBlockState(new BlockPos(6880,79,4759)));
    checks(p,q);
    if(!Boolean.getBoolean("walk"))for(String line:Files.readAllLines(Path.of("rides.txt"))){
      String[] fields=line.split(" ");
      String key=fields[0];
      int x=Integer.parseInt(fields[1]),y=Integer.parseInt(fields[2]),z=Integer.parseInt(fields[3]),n=Integer.parseInt(fields[4]);
      int exitX=Integer.parseInt(fields[5]),exitZ=Integer.parseInt(fields[6]);
      int r=Integer.parseInt(fields[7]);
      p.teleportTo(x+.5,y,z+3.5);q.teleportTo(x+.95,y,z+3.5);
      for(int i=(x-r)>>4;i<=(x+r)>>4;i++)for(int j=(z-r)>>4;j<=(z+r)>>4;j++){
        world.setChunkForced(i,j,true);world.getChunk(i,j);
      }
      for(int t=0;t<36;t++){world.tick(()->true);server.managedBlock(()->server.getPendingTasksCount()==0);while(world.getChunkSource().pollTask()){} Thread.sleep(15);}
      p.teleportTo(x+.5,y,z+.5);q.teleportTo(x+.95,y,z+.5);
      if(!world.getBlockState(new BlockPos(x,y-1,z)).is(net.minecraft.world.level.block.Blocks.GOLD_BLOCK))throw new AssertionError("No pad "+key);
      boolean dual=false,early=false;double distance=0,minGap=999;int aboard=0;
      var prev=p.position();
      for(int t=0;t<n+26;t++){
        if(t==70&&q.isPassenger())q.stopRiding();
        world.tick(()->true);world.tick(()->true);server.managedBlock(()->server.getPendingTasksCount()==0);while(world.getChunkSource().pollTask()){}
        if(p.getVehicle()!=null)p.getVehicle().positionRider(p);
        if(q.getVehicle()!=null)q.getVehicle().positionRider(q);
        if(p.isPassenger()){
          if(t>20)distance+=prev.distanceTo(p.position());
          aboard++;
          if(q.isPassenger()){
            dual=true;
            minGap=Math.min(minGap,q.position().distanceTo(p.position()));
          }
        }
        prev=p.position();
        if(t==71)early=!q.isPassenger()&&q.blockPosition().equals(new BlockPos(exitX,y,exitZ));
      }
      boolean done=p.blockPosition().equals(new BlockPos(exitX,y,exitZ))&&!p.isPassenger();
      System.out.printf("RESULT %s dual=%s early=%s full=%s aboard=%d/%d distance=%.2f gap=%.2f%n",key,dual,early,done,aboard,n,distance,minGap);
      verify(done && early && dual && distance>=5 && minGap>=1.5 && aboard==n, "FAILED "+key+" "+p.position()+" "+q.position());
      for(int i=(x-r)>>4;i<=(x+r)>>4;i++)for(int j=(z-r)>>4;j<=(z+r)>>4;j++)world.setChunkForced(i,j,false);
    }
    System.out.println("CHECK FINISH");
 }
 public static void main(String[] args){try{run();System.exit(0);}catch(Throwable t){t.printStackTrace();System.exit(1);}}
}
