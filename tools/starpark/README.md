# Starpark runtime · Java 26.3

For new rides and visual changes, follow the [modeling and in-game review guide](../../city-planning/visual-quality.md).

Use Python 3.10 or newer. The local Starpark release ZIP supplies the private site, installation checks, construction commands and anchor positions. Keep world data and generated ZIPs outside version control.

Run these commands from this directory.

    python3 -m unittest discover
    python3 build.py /path/to/local-starpark.zip
    python3 build.py /path/to/local-starpark.zip --output /path/to/rebuilt.zip

The first build command verifies every generated function against the tested release. The second writes a new data pack. It preserves the original checked installer, scenery, metadata, load tag and instructions.

Edit runtime.mcfunction.in for player scoring, boarding, dismounting, the four car bodies and proximity checks. Each file section becomes a function. motion.py computes the two-tick keyframes for the wheel, carousel, swings and slides.

Use a backup for game testing. Put one ZIP in the world's datapacks folder, reload and run /function starpark:apply near the site with the construction area clear. Keep the pack enabled for gameplay. To undo construction, restore the backup.
