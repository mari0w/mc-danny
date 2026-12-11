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
