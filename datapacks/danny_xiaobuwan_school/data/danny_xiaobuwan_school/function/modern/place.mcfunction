function danny_xiaobuwan_school:modern/teaching/place_0
function danny_xiaobuwan_school:modern/teaching/place_1
function danny_xiaobuwan_school:modern/teaching/place_2
function danny_xiaobuwan_school:modern/teaching/place_3
function danny_xiaobuwan_school:modern/teaching/place_4
function danny_xiaobuwan_school:modern/teaching/place_5
function danny_xiaobuwan_school:modern/teaching/place_6
function danny_xiaobuwan_school:modern/teaching/place_7
function danny_xiaobuwan_school:modern/library/place_0
function danny_xiaobuwan_school:modern/canteen/place_0
function danny_xiaobuwan_school:modern/guard/place_0
function danny_xiaobuwan_school:modern/gate/place_0
function danny_xiaobuwan_school:modern/washrooms/place_0
function danny_xiaobuwan_school:modern/washrooms/place_1
function danny_xiaobuwan_school:modern/table_tennis/place_0
function danny_xiaobuwan_school:modern/sports/place_0
function danny_xiaobuwan_school:modern/colors
function danny_xiaobuwan_school:gate_room_layout
function danny_xiaobuwan_school:library_layout
function danny_xiaobuwan_school:grounds_access
data merge block 5230 73 4815 {shop_sign_text:{first:"小布湾小学",second:"XIAOBUWAN PRIMARY",filtered_first:"小布湾小学",filtered_second:"XIAOBUWAN PRIMARY",open:1b}}
data merge block 5214 71 4797 {shop_sign_text:{first:"洗手间",second:"洗手台 · 接水处",filtered_first:"洗手间",filtered_second:"洗手台 · 接水处",open:1b}}
data modify storage danny_xiaobuwan_school:modern done set value 1b
function danny_xiaobuwan_school:classroom_layout
function danny_xiaobuwan_school:modern/track/check
tellraw @a {"text":"小布湾小学现代校舍已建成。","color":"green"}
