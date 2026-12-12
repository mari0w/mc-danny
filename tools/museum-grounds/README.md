# Museum grounds

Build a Java 26.3 data pack that installs the south garden and the paved gallery courtyard together. It needs Python 3.10+ and a local construction plan.

    python3 -m unittest discover -s tools/museum-grounds
    python3 tools/museum-grounds/build.py grounds-plan.json grounds.zip

The private distribution includes its own grounds-plan.json. Keep this file and generated packs outside version control. Each edit lists X, Y, Z, the expected Minecraft block state and its replacement, without the namespace. Use ordinary blocks without inventory or block entity data. Use a trusted plan with valid game states. The builder checks syntax only. A minimal example follows.

```json
{
  "garden": [[0, 64, 0, "dirt", "grass_block"], [1, 64, 0, "dirt", "moss_block"]],
  "court": [[0, 64, 0, "grass_block", "smooth_stone"]]
}
```

The courtyard follows the garden. Shared positions must agree on the intermediate state. The builder removes net zero changes and writes each remaining position once. The pack checks the dimension, installation marker, players, loaded chunks and original blocks before its first write. Only explicitly listed state properties are matched.

Back up the world. Test on a copy with the gallery already built. Place the ZIP in datapacks, run /reload and use /function bay_grounds:apply in the overworld near the site with all players outside its bounds. The pack accepts one installation per world. Use the backup to revert. Removing the pack leaves the blocks in place.
