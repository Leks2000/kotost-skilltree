# Building Kotost Skill Tree 0.7.2

Install the Horizon native mod SDK and cargo-horizon-mod. Build from this directory.
Use the Horizon and Mixins commits pinned in horizon-mod.toml for Minecraft 26.3.

```sh
cargo horizon-mod build
cargo horizon-mod check target/horizon-mod/kotost_skilltree.hmod
```

The graph, icon atlas and gem definitions are embedded in src/kst_*_data.rs.
This standalone port adds professions, synergies, path finding and mastery to the older Kotost port.
It uses data from Daripher's Passive Skill Tree 0.6.14a. See LICENSE and README.md.
Install Kotost Gems 0.2.0 separately for the gem items. Jewelry and quiver items are included.
