# Gallery finish builder

Build a Minecraft Java 26.3 gallery update from an existing gallery pack and a local paint plan. The palette uses flat warm-white walls, a neutral gray floor, recessed ceiling strips, concealed light blocks, and narrow graphite frames.

```sh
python3 build.py --plan local-plan.json \
  --data-pack existing-gallery.zip --photo-pack existing-photos.zip \
  --output gallery-build
```

The plan contains the installation namespace, an inclusive area for the construction check, and one record for each finish change. Each record contains X, Y, Z, the exact expected block state, and its new palette role.

```json
{
  "namespace": "demo_gallery",
  "bounds": [0, 64, 0, 8, 70, 8],
  "paint": [
    [2, 65, 1, "minecraft:oak_planks", "wall"]
  ]
}
```

Available roles are `wall`, `floor`, `ceiling`, `strip`, `wash`, and `air`. The original gallery pack provides `apply`, `verify_exhibits`, and the `completed` installation marker. Replace its data pack with the generated `datapack` folder. Enable `frame-overlay` above the original photo pack. The overlay resolves all photo textures from the original pack.

Run `/reload` and `/function <namespace>:apply` near the gallery. The installer checks all affected blocks before changing them and verifies the exhibit entities after applying the finish.

## Interior add-on

Run this command in the same directory with a local interior plan. Use Python 3.10 or newer. The script creates a new ZIP and leaves the existing gallery pack in place.

```sh
python3 interior.py --plan interior-plan.json --output gallery-interior.zip
```

The plan describes a single installation per world. Keep its coordinates and exhibit names in a private file outside the repository. See `test_interior.py` for a small example.

- `bounds` lists minimum X, floor Y, minimum Z, maximum X, maximum Y and maximum Z. The room needs five clear blocks above the floor.
- `exhibits` lists existing display tags ending in `_photo_N`, `_caption_N` or `_title_N`, where N is a numeric ID. Supply `before` and `after` arrays with X, Y, Z, scale and label. Use null for photo labels. The original gallery uses fixed rotations, uniform text scale and a photo depth of one.
- `fixtures` accepts `["canopy", centerX, centerZ, length, width]`, `["bench", x, z, length]`, `["tree", x, z]` and `["shrub", x, z]`. Benches extend along positive Z. They are decorative.
- `lights` lists the [X, Z] pairs where a bench or planter replaces a level-15 light. Other occupied cells must be air above light gray concrete.

Back up the world. Place the ZIP in the world's `datapacks` directory. Keep both photo resource packs enabled. Stand outside the rooms with the gallery loaded and run `/reload`, then `/function bay_interior:apply`. The function checks chunks, players, fixture locations and exhibit tags before changing the interior. It reuses the original photo displays. No tick function is needed.

Run `/function bay_interior:undo` before removing the ZIP. Undo restores the plan's original labels, positions, dimensions and block states. It overwrites subsequent edits to those display properties. Keep the same plan and ZIP until undo succeeds.

Run `python3 -m unittest -v` here to check the generator.
