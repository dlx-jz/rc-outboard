# RC outboard, rev A

An original 3D-printable outboard for the RC speedboat, rev A. The motor lies in the cowl and drives the propeller shaft through a toothed belt, so there are no gears to line up. **Concept: checked on the computer, not yet sliced, printed or run.**

The design is original, so printed copies can be sold. It contains none of the Tremendous Marine RC files.

## Size

| | Rev A |
|---|---|
| Height | 228 mm, top of cowl to bottom of fin |
| Cowl | 118 x 68 mm |
| Weight | about 630 g with a 540 motor (estimate) |
| Filament | about 180 g haze grey PETG, 130 g copper PETG |
| Steering | 30 degrees each way with a 16 mm servo arm |
| Height adjustment | 7 mm up or down |

With this outboard I estimate the boat at 3.1 kg. The cockpit floor sits about 7 mm above the water at the stern, up from about 2 mm with the earlier stand-in.

## Print (Flashforge Adventurer 5M, 0.4 mm nozzle)

7 files, already turned the right way up. Use PETG, 4 walls, 40% infill, 0.2 mm layers.

- **Leg halves:** flat face down. The belt slot is a 13 mm bridge, so check it in the preview. Clear any sag from the bearing pockets.
- **Bracket:** top face down. It has a bridge about 25 mm wide between the side webs.
- **Cowl:** top face down. **Motor mount:** motor face down.
- Print one leg half first and test the bearings in it before printing the rest.

## Parts to buy

| Qty | Part | Notes |
|---|---|---|
| 1 | 540-size brushed motor rated for 12 V, or a 3650 brushless motor | 36 mm body, two M3 holes 25 mm apart, up to 60 mm long. A cooling jacket up to 44 mm across fits. |
| 1 | HTD 3M belt, 357 mm loop, 6 or 9 mm wide (357-3M-06 or 357-3M-09) | 354 or 360 mm also fits the slots |
| 2 | HTD 3M pulley, 15 teeth, for the same belt width | One with a 4 mm hole for the propeller shaft. One to match the motor: 3.175 mm for most 540s, 3.175 mm or 5 mm for 3650s, so measure the motor shaft first. Up to 17.5 mm across and about 17 mm long. |
| 3 | 624-2RS sealed bearing, 4 x 13 x 5 mm | Stainless lasts longer |
| 1 | 4 mm stainless propeller shaft with M4 thread | 76 mm or more, cut to length |
| 1 | 4 mm drive dog and 36 to 40 mm propeller, 4 mm hole | Bought propeller, not printed |
| 1 | M5 x 70 bolt, washers and locknut | Steering pivot |
| 7 | M3 x 16 screws and nuts | Clamps the leg halves |
| 4 | M3 x 12 screws and nuts | Motor mount |
| 4 | M3 x 8 self-tapping screws | Cowl |
| - | M3 motor screws, ball link, 2 mm pushrod, silicone sealant, waterproof grease | |

A 9 mm belt is the stronger choice. The bracket uses the same four M4 x 25 bolts as the hull and **replaces the hull's `outboard_plate`**.

## Assembly

1. Push the shaft through the bearings, spacers and lower pulley, and lay them in one leg half. The printed spacers should just fill the gaps beside the pulley. Pulley lengths vary, so trim or shim them.
2. Tighten the pulley screws on the shaft with thread-lock. Loop the belt around the pulley and out of the top.
3. Pack the space between the two rear bearings with grease. Run a thin line of silicone around the joint, keep it out of the belt slot, and screw the halves together. Do not use epoxy, so you can open it again.
4. Bolt the motor mount to the deck, then fit the motor and its pulley. Lift the motor to tension the belt: it should flex a little under a finger. Slide the mount to line the belt up.
5. Bolt the bracket to the hull. Fit the leg and push the M5 bolt in **from below**, with the locknut on top, just tight enough to turn freely.
6. Fit the ball link about 6 mm below the deck, on whichever side your servo arm uses. Set the servo so it cannot push past 30 degrees.
7. Route the motor wires out of the front of the cowl with enough slack to steer. For a water-cooled motor, push the hose into the water channel on top of the deck and out through the hole at the back. Plug the channel if you do not use it.

## First tests

1. Spin it slowly by hand, then at low power out of the water for a few seconds only. Keep hands clear of the belt and propeller.
2. Run it in a tub. Stop and feel the motor and lower bearings for heat after one minute.
3. Drain and dry the leg after each run, and grease the rear bearings.
4. Start with a 36 mm propeller and three-cell battery. Move up only if the motor stays cool.

## What could go wrong

- **Water in the leg.** The bearing seals slow water but will not keep it all out. The leg opens above the waterline, so it should not flood the boat, but a wet belt can throw water at the motor. Use a waterproof motor.
- **Belt speed.** The belt maker's 111 N per inch figure is for the weaker 2 mm belt; the 3 mm HTD belt used here is rated 285 N per inch, or about 67 N for 6 mm and 101 N for 9 mm. A 150 W motor at 15,000 rpm pulls about 13 N by my sums. That rating is for under 300 rpm, so running this fast is unproven.
- **Speed limit.** Keep the shaft under about 25,000 rpm. One maker lists 32,000 rpm as the maximum for this bearing.
- **Pulleys.** Check the exact hole, width and length with the seller before ordering. Several listings are unclear.

## Checks done

- No collisions between printed parts and modelled hardware, on its own or on the boat.
- Nothing touches when steering up to 45 degrees at the lowest, middle and highest mounting positions.
- The steering rod clears everything at 0, 15 and 30 degrees each way, at all three heights.
- Motors up to 44 mm across and 60 mm long fit at both ends of the belt adjustment.
- Every print file is a sealed solid and fits the bed.
- Not checked: strength, slicing, leaks, heat, vibration, thrust, speed and fit with real parts.

## Sources (checked 30 December 2026)

- Belt strength table: https://fab.cba.mit.edu/classes/865.21/topics/mechanical_design/reference/BeltTensileProperties.pdf
- Belt, search listing only: https://www.mrosupply.com/products/2232287/as-markdown/
- 15-tooth pulley size, search listing only: https://uk.rs-online.com/web/p/belt-pulleys/2365415
- 15-tooth pulleys in small hole sizes, search listing only: https://www.ebay.com/itm/175934755122
- Bearing size and speed, search listing only: https://www.mcmaster.com/product/4481N78/
- 540 motor mounting, search listing only: https://hobbyking.com/en_us/1-10-540-carbon-brushed-motor-27t.html
- 3650 motor size: https://www.amainhobbies.com/dynamite-3650-4pole-brushless-marine-motor-2000kv-dynm3900/p358337
