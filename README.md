# Fidget Spinner

A parametric three-arm fidget spinner modeled in Python with `cadbuildr.foundation`.

![Fidget spinner preview](preview.png)

## Parts & Assembly

- `fidget/fidget_spinner_assy.py` — `RoundedTriangularBody` (three-arm arc profile with four bearing bores, 6 mm thick, 50 mm arm offset) and `AssembledBearingBody` (body, four 626D bearings, and top/bottom finger holders).
- `fidget/ball_bearing_part.py` — `BallBearing626D` (19 mm OD × 6 mm ID × 6 mm height bearing ring).
- `fidget/spinner_holder_part.py` — `SpinnerHolder` (lathed finger cap with a 2.9 mm fit radius for the 6 mm bearing bore, 3.5 mm bearing lip, and 10 mm finger grip).

## Viewing & Editing

Open any view script in CADbuildr Prototype or run it directly in Python:

- `fidget/fidget_spinner_assy.py` — full assembled spinner
- `views/spinner_holder.py` — single finger holder
- `views/ball_bearing.py` — single 626D ball bearing

Key dimensions are defined as class constants on `RoundedTriangularBody`, `BallBearing626D`, and `SpinnerHolder`. Update matching fit dimensions together when changing bearing size or body thickness.
