import pya

layout = pya.Layout()
layout.read(input_gds)

top = layout.top_cell()
bbox = top.dbbox()

print("Top cell:", top.name)
print("Cell count:", layout.cells())
print("Bounding box:", bbox)

view = pya.LayoutView()
view.load_layout(input_gds, 0)
view.max_hier()
view.zoom_fit()

view.save_image(output_dir + "/final_layout.png", 2000, 2000)

# Capture central 10% of the design
cx = (bbox.left + bbox.right) / 2
cy = (bbox.bottom + bbox.top) / 2

dx = bbox.width() * 0.05
dy = bbox.height() * 0.05

view.zoom_box(pya.DBox(
    cx - dx, cy - dy,
    cx + dx, cy + dy
))

view.save_image(output_dir + "/routing_detail.png", 1800, 1800)

print("PASS: Layout screenshots saved")
