# WP05 virtual ATE review

Run `wp05_20261215T065841Z` compared ideal and nonideal electrical access at TT, 27 °C, nominal 1.2 V, 20 ps ramps. Each panel overlays the ngspice reference, compiled M3 socket and sampled receiver. The lower panels report external current and differential supply loss relative to nominal. All figures are available as PDF, SVG and PNG.

![Loaded inverter](inv_loaded.png)

The 100 fF probe plus 10 fF receiver pushes inverter delay beyond 120 ps. The 5 fF diagnostic probe meets that delay screen.

![Loaded driver](driver_loaded.png)

The four-stage driver settles into the 5 pF receiver. The programmed supply dip and decoupling change source-current demand.

![Protected inverter](pad_loaded.png)

Standalone protected access exceeds 3 mA. This boundary includes the WP03C hybrid pad and protection network.

[Measurements](measurements.csv) and [correlation](correlation.csv) use unit suffixes. Maximum errors in milli-units mean mV for voltages and mA for current. Blank entries indicate unavailable measurements. The [case index](../../../design/wp05/wp06.json) identifies source files, hashes, configuration and eligibility. See the [engineering record](../../wp05.md) for limits and assumptions.
