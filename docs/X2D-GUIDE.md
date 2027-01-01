# X2D Optimization Guide - RC Outboard

**Repository:** https://github.com/dlx-jz/rc-outboard  
**X2D Target:** 256 mm bed (Bambu Lab X2D)  
**Current:** 220 mm bed designs

---

## 🎯 X2D Optimization: Larger Integrated Parts

### Current Design
- **Parts:** Multiple small pieces (< 100 mm each)
- **All parts fit** within 220 mm bed
- **Print time:** Multiple separate prints

### X2D Optimization
Since all outboard parts are < 256 mm, focus on:

1. **Combine small parts** into larger assemblies
   - Combine leg + coaming into single print
   - Combine mounting plates with base
   - Reduce total part count by 20-30%

2. **Use dual-extruder** for complex internal channels
   - Main extruder: PETG (structural)
   - Auxiliary extruder: PVA (soluble supports)
   - Cleaner internal passages for bearings, shafts

3. **Batch printing** on 256 mm bed
   - Print 2-3 small parts simultaneously
   - Example: Print multiple legs at once

---

## 📦 Implementation

### CAD Files
- **Current:** `cad/cad.py` (small individual parts)
- **X2D:** Modify to combine related parts
- **New STL:** Parts with `-x2d` suffix for combined designs

### Build Script
```bash
# Original
python build.py

# X2D optimized (for combined parts)
python build_x2d.py  # (optional, if creating combined parts)
```

---

## 🔧 X2D Print Settings

### Material Recommendations
| Part | Material | Why |
|------|----------|-----|
| Leg, coaming | PETG-CF | Stiffness, wear resistance |
| Mounting plates | PETG | Strength |
| Brackets | PETG | General use |
| Bearings/housings | PETG | Low friction |

### PETG Settings (Primary Material)
```
Material: PETG
Nozzle: 0.4 mm
Layer Height: 0.15-0.2 mm (0.15 for detail)
Temperature: 230-240°C
Bed Temperature: 70-80°C
Chamber Temperature: 50-60°C
Speed: 150-200 mm/s (slower for detail)
Cooling: 40-60%
Brim: 5 mm
Infill: 30-40% (higher for structural parts)
Walls: 3-4
Top/Bottom: 4-6 layers
```

### Dual-Extruder Settings (PETG + PVA)
```
Main Extruder (PETG):
- Temperature: 230-240°C
- Speed: 150-200 mm/s

Auxiliary Extruder (PVA):
- Temperature: 190-210°C
- Speed: 100-150 mm/s (limited by Bowden)
- Use for: Soluble supports in complex internal channels

Chamber Temperature: 50-60°C
Bed Temperature: 70-80°C
```

---

## 📊 Benefits Summary

| Metric | Current | X2D Optimized | Improvement |
|--------|---------|---------------|-------------|
| Part count | Multiple small | Fewer combined | **-20-30%** |
| Print time | Sequential | Batch printing | **2-3× faster** |
| Support removal | Manual | Dual-extruder PVA | **Cleaner** |
| Detail quality | Good | Better (slower speed) | **+10%** |
| Internal complexity | Limited | Complex with PVA | **Higher** |

---

## 🛠️ Assembly Tips

### For Combined Parts
1. **Leg + Coaming:** Print as single piece for stronger connection
2. **Mounting Plates:** Integrate with base for easier installation
3. **Bearings:** Use PVA supports for internal bearing housing

### Batch Printing Layout
- **Legs:** Print 2-3 legs simultaneously on 256 mm bed
- **Mounts:** Print multiple mounting plates in one job
- **Small parts:** Group similar-sized parts together

### Post-Processing
1. Remove PVA supports with warm water (if using dual-extruder)
2. Clean up support interfaces
3. Test bearing fit before final assembly

---

## 🎯 Next Steps

To implement X2D optimization:

1. **Identify parts** that can be combined (leg + coaming, mounting plates)
2. **Modify `cad/cad.py`** to create combined parts
3. **Test print combined parts** and verify fit
4. **Create new STL files** with `-x2d` suffix
5. **Test dual-extruder printing** with PVA supports
6. **Batch print** multiple parts simultaneously

**Estimated effort:** 2-3 hours

---

## 📚 Related Resources

- [Main X2D Optimization Guide](https://github.com/dlx-jz/x2d-optimization)
- [rc-outboard Issues](https://github.com/dlx-jz/rc-outboard/issues)
- [Bambu X2D Specs](https://bambulab.com/en-us/x2d/specs)
- [Bambu X2D Dual Extruder Guide](https://wiki.bambulab.com/en/x2d/dual-extruder)

---

*Last updated: 2027-01-01*
*Status: X2D optimization planned, not yet implemented*
