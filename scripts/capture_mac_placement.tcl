read_db $::env(INPUT_ODB)

set block [ord::get_db_block]
set die [$block getDieArea]
set dbu [$block getDbUnitsPerMicron]

set x1 [expr {double([$die xMin]) / $dbu}]
set y1 [expr {double([$die yMin]) / $dbu}]
set x2 [expr {double([$die xMax]) / $dbu}]
set y2 [expr {double([$die yMax]) / $dbu}]

puts "Die bounds: $x1 $y1 $x2 $y2"

gui::fit
gui::save_image $::env(OUTPUT_PNG) $x1 $y1 $x2 $y2

puts "PASS: Screenshot saved"
