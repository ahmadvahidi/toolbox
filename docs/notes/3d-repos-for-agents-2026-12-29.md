# ۲۰ ریپوی اوپن‌سورس سه‌بعدی برای ایجنت‌های هوش مصنوعی

> منبع: پست @code.cloude در اینستاگرام (کاروسل «سه‌بعدی») — آمار ستاره‌ها از GitHub API در دسامبر ۲۰۲۶.
> مجموع ستاره‌ها: ~۳۷۷ هزار ⭐
> نکته: لایسنس‌ها یکدست نیستند؛ قبل از استفادهٔ تجاری چک کن. این فهرست را به ایجنتت بده تا فقط چیزی را نصب کند که برای بیلد سه‌بعدی‌ات لازم است.

## با این سه تا شروع کن
1. **Blender MCP** — اتصال ایجنت به Blender از طریق MCP
2. **Three.js** — ساخت و نمایش صحنهٔ سه‌بعدی در وب
3. **TRELLIS** — تولید مدل سه‌بعدی از عکس/متن

## ۱) مدل‌سازی و CAD

| ریپو | لینک | ⭐ | لایسنس | توضیح |
|---|---|---|---|---|
| Blender MCP | https://github.com/ahujasid/mcp-for-blender | 42,233 | GPL-3.0 | اتصال ایجنت به Blender از طریق MCP |
| FreeCAD | https://github.com/FreeCAD/FreeCAD | 37,112 | LGPL-2.1 | CAD پارامتریک اوپن‌سورس |
| OpenSCAD | https://github.com/openscad/openscad | 11,048 | custom | CAD برنامه‌نویسی‌شده (کد → مدل) |
| CadQuery | https://github.com/CadQuery/cadquery | 6,496 | custom | CAD با پایتون |
| Manifold | https://github.com/elalish/manifold | 2,584 | Apache-2.0 | بولی/جغرافی سریع و مطمئن برای مش‌ها |

## ۲) عکس/متن به سه‌بعدی

| ریپو | لینک | ⭐ | لایسنس | توضیح |
|---|---|---|---|---|
| Gaussian Splatting | https://github.com/graphdeco-inria/gaussian-splatting | 24,840 | custom | بازسازی سه‌بعدی از عکس با 3DGS |
| Hunyuan3D-2 | https://github.com/Tencent-Hunyuan/Hunyuan3D-2 | 16,209 | custom | تولید مدل سه‌بعدی از عکس/متن (تنسنت) |
| TRELLIS | https://github.com/microsoft/TRELLIS | 14,738 | MIT | تولید سه‌بعدی ساخت‌یافته (مایکروسافت) |
| nerfstudio | https://github.com/nerfstudio-project/nerfstudio | 12,423 | Apache-2.0 | جعبه‌ابزار NeRF / Gaussian Splatting |
| TripoSR | https://github.com/VAST-AI-Research/TripoSR | 7,839 | MIT | تک‌عکس → مش، سریع |

## ۳) وب و شیدر

| ریپو | لینک | ⭐ | لایسنس | توضیح |
|---|---|---|---|---|
| Three.js | https://github.com/mrdoob/three.js | 123,255 | MIT | موتور سه‌بعدی وب |
| SuperSplat | https://github.com/playcanvas/supersplat | 10,901 | MIT | ادیتور Gaussian Splatting در مرورگر |
| model-viewer | https://github.com/google/model-viewer | 8,493 | Apache-2.0 | کامپوننت نمایش مدل سه‌بعدی (گوگل) |
| gsplat | https://github.com/nerfstudio-project/gsplat | 6,146 | Apache-2.0 | کرنل‌های سریع Gaussian Splatting |
| Lygia | https://github.com/patriciogonzalezvivo/lygia | 3,702 | custom | کتابخانهٔ شیدر (GLSL) چندزبانه |

## ۴) انسان دیجیتال و پایپ‌لاین

| ریپو | لینک | ⭐ | لایسنس | توضیح |
|---|---|---|---|---|
| LivePortrait | https://github.com/KlingAIResearch/LivePortrait | 19,956 | custom | انیمیت چهره از عکس (Kuaishou) |
| Open3D | https://github.com/isl-org/Open3D | 14,409 | custom | پردازش ابر نقطه/مش در پایتون |
| MeshLab | https://github.com/cnr-isti-vclab/meshlab | 6,035 | GPL-3.0 | پاک‌سازی و ادیت مش |
| InstantMesh | https://github.com/TencentARC/InstantMesh | 4,706 | Apache-2.0 | تک‌عکس → مش (TencentARC) |
| trimesh | https://github.com/mikedh/trimesh | 3,809 | MIT | کتابخانهٔ پایتونی مش |

---

## چطور به ایجنت بدهیم
- برای هر ریپو فقط بخش «Quickstart/Install» را بخوان و در یک venv جدا نصب کن (پایتون ۳٫۱۰+ یا Node 20+).
- مدل‌های سنگین (Hunyuan3D-2، TRELLIS، Gaussian Splatting، InstantMesh) به GPU نیاز دارند؛ روی CPU فقط CAD و کتابخانه‌ها (trimesh، Open3D، Manifold، model-viewer/SuperSplat در مرورگر) عملی‌اند.
- لایسنس‌های «custom/NOASSERTION» را قبل از کار تجاری با دقت بخوان (چند تا Research-only هستند).
- اگر فقط می‌خواهی نمایش بدهی: Three.js + model-viewer سریع‌ترین راه است؛ برای ادیت اسپلت: SuperSplat (وب) یا gsplat.

## اسکریپت کلون (دلبخواه)
```bash
mkdir -p 3d-repos && cd 3d-repos
for r in \
  ahujasid/mcp-for-blender FreeCAD/FreeCAD openscad/openscad CadQuery/cadquery elalish/manifold \
  graphdeco-inria/gaussian-splatting Tencent-Hunyuan/Hunyuan3D-2 microsoft/TRELLIS \
  nerfstudio-project/nerfstudio VAST-AI-Research/TripoSR mrdoob/three.js playcanvas/supersplat \
  google/model-viewer nerfstudio-project/gsplat patriciogonzalezvivo/lygia \
  KlingAIResearch/LivePortrait isl-org/Open3D cnr-isti-vclab/meshlab TencentARC/InstantMesh mikedh/trimesh; do
  git clone --depth 1 "https://github.com/$r.git" "$(basename $r)"
done
```
