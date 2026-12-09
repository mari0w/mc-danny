$data modify storage danny_shop_fitout:identity sign set from block $(x) $(y) $(z) shop_sign_text
$setblock $(x) $(y) $(z) nina_mc_mod:street_identity_sign[style=$(style),facing=$(facing),color=original,lit=true] strict
$setblock $(x1) $(y) $(z1) nina_mc_mod:street_identity_panel[style=$(style),facing=$(facing),color=original,lit=true] strict
$setblock $(x2) $(y) $(z2) nina_mc_mod:street_identity_panel[style=$(style),facing=$(facing),color=original,lit=true] strict
$data modify block $(x) $(y) $(z) shop_sign_text set from storage danny_shop_fitout:identity sign
data remove storage danny_shop_fitout:identity sign
scoreboard players add #shops danny_identity 1
