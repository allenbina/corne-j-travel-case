import sys; P=sys.argv[1]+'/'
# shared text: outlines in case-file coordinates (mm), then centred
edge=[(14.75,-.25),(30.34,8.53),(70.29,14.52),(80.58,28.65),(138.31,28.65),(138.31,90.28),(100.31,90.28),(100.31,95.06),(81.31,95.06),(81.31,97.43),(57.67,97.43),(57.67,95.06),(38.67,95.06),(38.67,92.69),(19.66,92.69),(19.66,90.39),(0,90.39),(0,25.42)]
hull=edge[:5]+[(138.31,90.28),(100.31,95.06),(81.31,97.43),(57.67,97.43),(38.67,95.06),(19.66,92.69),(0,90.39),(0,25.42)]
CX,CY=69.15,48.6
c=lambda p:(round(p[0]-CX,2),round(p[1]-CY,2))
pl=lambda L:'['+', '.join('[%g mm, %g mm]'%c(p) for p in L)+']'
E='  // The outer edge of the keyboard case, traced from its maker\'s 3D file.\n  let edge = '+pl(edge)+'\n'
H='  // The same edge with its small steps smoothed into a shallow arch.\n  let hull = '+pl(hull)+'\n'
zone=pl([(-10,8.07),(10,19.8),(10,86),(23,86),(23,100),(-10,100)])
Z='  // Where the rim beside the screen stands higher than the rest.\n  let high_zone = '+zone+'\n'
stack='''  param felt = 1.2 mm in 0.5..3 mm "Felt thickness"
  param feet = 3.5 mm in 1..6 mm "Height allowed for the rubber feet"
  param plate = 2.4 mm in 1.6..4 mm "Divider thickness"
  param rim = 10 mm in 8..14 mm "Case bottom to rim"
  param high_rim = 3.4 mm in 0..6 mm "Extra rim height by the screen"
'''
def w(n,s): open(P+n+'.txt','w',encoding='utf-8',newline='\n').write(s)
w('shell.part','''partdown 3
part "Shell" {
  material "PETG"
  color "#d8d2c4"
  made by print(walls: 3, infill: 15)
  or made by print(process: "SLS"), material "PA12"

'''+stack+'''  // The user measured 18 from the case bottom to the joystick top.
  param nib = 18 mm in 14..26 mm "Case bottom to joystick top"
  param headroom = 1.5 mm in 0.5..5 mm "Air above the joystick"
  param side_gap = 0.3 mm in 0..1.5 mm "Play beside the felt"
  param wall = 2.8 mm in 2.4..5 mm "Wall"
  param roof = 2.4 mm in 1.6..5 mm "Roof"
  // why: the rim is only 2 mm wide, and keycaps start 2.4 mm in from the edge
  param lap = 1.5 mm in 0.8..1.8 mm "Ledge under the rim"
  param strap = 20 mm in 15..30 mm "Strap width"

'''+E+H+Z+'''
  let gap = felt + side_gap
  let ledge = plate / 2 + felt + feet + rim + felt
  let ceiling = plate / 2 + felt + feet + nib + headroom
  let strap_x = -14 mm
  let lane = strap + 2 mm

  // The outside follows the keyboard, with soft corners.
  sketch body_plan on xy { outline = round(offset(polygon(hull), gap + wall), 4 mm) }
  body = extrude(body_plan, ceiling + roof)
  // A bevel all round that prints without supports.
  roof_edge = chamfer(edges(body.top, body.sides), 2.4 mm)

  // Two low ribs keep the strap from sliding off.
  sketch rib_plan on xy {
    fat = round(offset(polygon(hull), gap + wall + 1.6 mm), 4 mm)
    bands = rect(3.2 mm, 200 mm, center: [strap_x - lane / 2 - 1.6 mm, 0]) + rect(3.2 mm, 200 mm, center: [strap_x + lane / 2 + 1.6 mm, 0])
    ribs = fat & bands
  }
  ribs = extrude(rib_plan, ceiling + roof - 4 mm)

  // Open space for the keycaps, screen and joystick.
  sketch keys_plan on xy(ceiling) { keys = offset(polygon(edge), -lap) }
  key_space = cut(keys_plan, depth: ceiling)
  // The keyboard drops in here, and its rim lands on the ledge this leaves.
  sketch seat_plan on xy(ledge) { seat = round(offset(polygon(edge), gap), 1 mm) }
  seat = cut(seat_plan, depth: ledge)
  // A deeper ledge for the taller rim beside the screen.
  sketch high_plan on xy(ledge + high_rim) { high = round(offset(polygon(edge), gap), 1 mm) & polygon(high_zone) }
  high_seat = cut(high_plan, depth: high_rim + 1 mm)
  // The divider keys in here, so the two shells can't slide sideways.
  sketch key_plan on xy(plate / 2 + 0.1 mm) { key = round(offset(polygon(edge), gap + 1.4 mm), 1.5 mm) }
  divider_seat = cut(key_plan, depth: plate / 2 + 0.1 mm)
  // Finger windows for lifting the keyboard out.
  sketch window_plan on xz { window = circle(r: 12 mm, center: [36 mm, 0]) }
  windows = cut(window_plan)

  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame print_bed = place(body.top, at: [0, 0])
}
''')
w('divider.part','''partdown 3
part "Divider" {
  material "PETG"
  color "#d97757"
  made by print(walls: 3, infill: 20)
  or made by laser, material "Birch plywood" (density: 680 kg/m3)

  param plate = 2.4 mm in 1.6..4 mm "Divider thickness"
  param felt = 1.2 mm in 0.5..3 mm "Felt thickness"
  param side_gap = 0.3 mm in 0..1.5 mm "Play beside the felt"

'''+E+'''
  // It reaches into both shells, 0.2 mm loose all round.
  sketch plan on xy(-plate / 2) { outline = round(offset(polygon(edge), felt + side_gap + 1.2 mm), 1.5 mm) }
  sheet = extrude(plan, plate)
  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame print_bed = place(sheet.bottom, at: [0, 0])
}
''')
w('felt-pad.part','''partdown 3
part "Divider felt" {
  material "Felt" (density: 200 kg/m3)
  color "#5f7f73"
  made by cut

  param felt = 1.2 mm in 0.5..3 mm "Felt thickness"
  param plate = 2.4 mm in 1.6..4 mm "Divider thickness"

'''+E+'''
  // Lies on the divider, where the rubber feet rest.
  sketch plan on xy(plate / 2) { outline = polygon(edge) }
  pad = extrude(plan, felt)
  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('felt-ledge.part','''partdown 3
part "Ledge felt" {
  material "Felt" (density: 200 kg/m3)
  color "#5f7f73"
  made by cut

'''+stack+'''  param lap = 1.5 mm in 0.8..1.8 mm "Ledge under the rim"

'''+E+Z+'''
  let top = plate / 2 + felt + feet + rim
  // A thin strip that the keyboard rim rests on.
  sketch low_plan on xy(top) { low = offset(polygon(edge), felt) - offset(polygon(edge), -lap) - polygon(high_zone) }
  low = extrude(low_plan, felt)
  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('felt-side.part','''partdown 3
part "Side felt" {
  material "Felt" (density: 200 kg/m3)
  color "#5f7f73"
  made by cut

'''+stack+'''  param side_gap = 0.3 mm in 0..1.5 mm "Play beside the felt"

'''+E+'''
  // One long strip around the inside wall.
  sketch plan on xy(plate / 2 + 0.3 mm) { strip = offset(polygon(edge), felt + side_gap) - offset(polygon(edge), side_gap) }
  strip = extrude(plan, felt + feet + rim - 0.3 mm)
  // Clear of the finger windows.
  sketch window_plan on xz { window = circle(r: 12 mm, center: [36 mm, 0]) }
  windows = cut(window_plan)
  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
t=open(P+'felt-ledge.part.txt',encoding='utf-8').read()
w('felt-high.part',t.replace('"Ledge felt"','"Screen-side ledge felt"').replace('// A thin strip that the keyboard rim rests on.','// The strip under the taller rim beside the screen.').replace('sketch low_plan on xy(top) { low = offset(polygon(edge), felt) - offset(polygon(edge), -lap) - polygon(high_zone) }','sketch low_plan on xy(top + high_rim) { low = (offset(polygon(edge), felt) - offset(polygon(edge), -lap)) & polygon(high_zone) }'))
keys=[(126.5,78.2),(107.5,78.2),(107.5,59.2),(126.5,59.2),(126.5,40.2),(107.5,40.2),(88.5,45),(88.5,64),(88.5,83),(69.5,85.4),(69.5,66.3),(69.5,47.3),(50.5,45),(31.5,42.6),(31.5,61.6),(50.5,64),(50.5,83),(31.5,80.6),(60,25.8)]
w('keyboard.part','''partdown 3
part "Keyboard half" {
  // rough: a plain stand-in for the keyboard, only for checking the fit
  material "Keyboard" (density: 900 kg/m3)
  color "#2a2b2e"
  bought
  designation "Corne-J Choc, right half"

'''+stack+'''  param nib = 18 mm in 14..26 mm "Case bottom to joystick top"

'''+E+Z+'''
  let base = plate / 2 + felt + feet
  // The case, up to its rim.
  sketch case_plan on xy(base) { outline = round(polygon(edge), 0.8 mm) }
  case = extrude(case_plan, rim)
  // The taller rim beside the screen.
  sketch high_plan on xy(base) { high = (round(polygon(edge), 0.8 mm) - offset(polygon(edge), -2.2 mm)) & polygon('''+pl([(-10,10.24),(10,21.97),(10,87),(21.65,87),(21.65,100),(-10,100)])+''') }
  high = extrude(high_plan, rim + high_rim)
  // Keycaps, drawn a little large.
  sketch caps_plan on xy(base + rim - 1 mm) {
    caps = repeat(rect(18 mm, 18 mm, corner: 2 mm), at: '''+pl(keys)+''')
    thumb_a = move(turn(rect(18 mm, 18 mm, corner: 2 mm), 15 deg), by: ['''+'%g mm, %g mm'%c((39,22.6))+'''])
    thumb_b = move(turn(rect(18 mm, 18 mm, corner: 2 mm), 30 deg), by: ['''+'%g mm, %g mm'%c((19.1,15.5))+'''])
  }
  caps = extrude(caps_plan, nib - rim + 0.5 mm)
  sketch nib_plan on xy(base + rim - 1 mm) { nib = circle(d: 10 mm, center: ['''+'%g mm, %g mm'%c((12.1,33.9))+''']) }
  joystick = extrude(nib_plan, nib - rim + 1 mm)
  // Rubber feet, at the full height allowed.
  sketch feet_plan on xy(base) { feet = repeat(circle(d: 10 mm), at: '''+pl([(8.5,81.4),(18.5,12.9),(128.4,79.9),(128.5,36.9)])+''') }
  pads = extrude(feet_plan, feet, down: true)
  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('strap.part','''partdown 3
part "Velcro strap" {
  material "Nylon webbing" (density: 600 kg/m3)
  color "#3f4a54"
  bought
  designation "Hook-and-loop strap, 20 mm x 400 mm"

  param strap = 20 mm in 15..30 mm "Strap width"
  param thick = 1.5 mm in 1..3 mm "Strap thickness"
  param height = 55.6 mm in 40..80 mm "Height of the closed case"
'''+H+'''
  let strap_x = -14 mm
  // Wraps the short way round. Its ends, which overlap, are not drawn.
  sketch loop_plan on xy(-height / 2 - thick) {
    loop = (round(offset(polygon(hull), 4.3 mm + thick), 6 mm)) & rect(strap, 200 mm, center: [strap_x, 0])
  }
  loop = extrude(loop_plan, height + 2 * thick)
  sketch hollow_plan on xy(-height / 2) { hollow = round(offset(polygon(hull), 4.3 mm), 5 mm) }
  hollow = cut(hollow_plan, depth: height, up_only: true)
  frame seam = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
'''.replace("on xy(-height / 2) { hollow","on xy(height / 2) { hollow").replace(", up_only: true",""))
w('test-ring.part','''partdown 3
part "Test ring" {
  material "PETG"
  color "#d8d2c4"
  made by print(walls: 2, infill: 15)

  use shell = part("shell.part")
  let ledge = shell.plate / 2 + shell.felt + shell.feet + shell.rim + shell.felt

  // A thin slice of the real shell, so it fits just as the case will.
  slice = import("shell.part")
  low_side = cut(below: xy(ledge - 4 mm))
  high_side = cut(above: xy(ledge + shell.high_rim + 1.2 mm))
'''+H+'''  // Trimmed to a slim band to save plastic.
  sketch band_plan on xy(ledge - 5 mm) { band = round(offset(polygon(hull), shell.felt + shell.side_gap + 1.6 mm), 4 mm) }
  band = cut(band_plan, outside: true)

  frame print_bed = place(origin: [0, 0, ledge + shell.high_rim + 1.2 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame base = place(origin: [0, 0, ledge + shell.high_rim + 1.2 mm], z: [0, 0, 1], x: [1, 0, 0])
}
''')
parts=[('shell','shell'),('keyboard','keyboard'),('ledge_felt','felt-ledge'),('high_felt','felt-high'),('side_felt','felt-side'),('pad','felt-pad')]
s='''partdown 3
assembly "Corne-J travel case" {
  use divider = part("divider.part")
'''
for a,f in parts: s+='  use top_%s = part("%s.part")\n  use bottom_%s = part("%s.part", mirror: xy)\n'%(a,f,a,f)
s+='  use strap = part("strap.part")\n  use ring = part("test-ring.part")\n\n  frame middle = place(origin: [0, 0, 27.8 mm], z: [0, 0, 1], x: [1, 0, 0])\n  joint divider_place = fixed(middle, divider.seam, same_way: true)\n'
for a,f in parts: s+='  joint top_%s_place = fixed(middle, top_%s.seam, same_way: true)\n  joint bottom_%s_place = fixed(middle, bottom_%s.seam)\n'%(a,a,a,a)
s+='''  joint strap_place = fixed(middle, strap.seam, same_way: true)
  // The test ring is a separate print, so it stands apart, its bed side down.
  frame ring_spot = place(origin: [0, 135 mm, 0], z: [0, 0, 1], x: [1, 0, 0])
  joint ring_place = fixed(ring_spot, ring.base)
}
'''
w('main.asm',s)
