Last updated: 2026-12-06

# مكتبة thop للغة APL

مكتبة thop للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `thop`.

## التثبيت

```
عمار مكتبة تحميل thop
```

أو من داخل مشروعك:

```apl
استورد thop
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `thop`، فلازم تكون متسطبة:

```
pip install thop
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 28، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ثوب_رن_هوكس_عدد_جرو` | `thop.rnn_hooks.count_gru` | دالة |
| `ثوب_رن_هوكس_عدد_جرو_سيل` | `thop.rnn_hooks.count_gru_cell` | دالة |
| `ثوب_رن_هوكس_عدد_رن` | `thop.rnn_hooks.count_rnn` | دالة |
| `ثوب_رن_هوكس_عدد_رن_سيل` | `thop.rnn_hooks.count_rnn_cell` | دالة |
| `ثوب_رن_هوكس_عدد_لستم` | `thop.rnn_hooks.count_lstm` | دالة |
| `ثوب_رن_هوكس_عدد_لستم_سيل` | `thop.rnn_hooks.count_lstm_cell` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_زيرو_وبس` | `thop.vision.basic_hooks.zero_ops` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_اداب_افجبول` | `thop.vision.basic_hooks.count_adap_avgpool` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_افجبول` | `thop.vision.basic_hooks.count_avgpool` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_بريلو` | `thop.vision.basic_hooks.count_prelu` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_بيلينير` | `thop.vision.basic_hooks.count_bilinear` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_سوفتماكس` | `thop.vision.basic_hooks.count_softmax` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_كونف_ند` | `thop.vision.basic_hooks.count_convNd` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_كونفت_ند` | `thop.vision.basic_hooks.count_convtNd` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_لينير` | `thop.vision.basic_hooks.count_linear` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_مولتيهيد_اتينتيون` | `thop.vision.basic_hooks.count_multihead_attention` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_نورماليزاتيون` | `thop.vision.basic_hooks.count_normalization` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_وبسامبل` | `thop.vision.basic_hooks.count_upsample` | دالة |
| `ثوب_فيسيون_باسيك_هوكس_عدد_يمبيدينج` | `thop.vision.basic_hooks.count_embedding` | دالة |
| `ثوب_فيسيون_كالك_فونك_كالكولات_باراميتيرس` | `thop.vision.calc_func.calculate_parameters` | دالة |
| `ثوب_فيسيون_كالك_فونك_كالكولات_زيرو_وبس` | `thop.vision.calc_func.calculate_zero_ops` | دالة |
| `ثوب_فيسيون_كالك_فونك_كالكولات_سوفتماكس` | `thop.vision.calc_func.calculate_softmax` | دالة |
| `ثوب_فيسيون_كالك_فونك_كالكولات_كونف_2_د_فلوبس` | `thop.vision.calc_func.calculate_conv2d_flops` | دالة |
| `ثوب_فيسيون_كالك_فونك_كالكولات_لينير` | `thop.vision.calc_func.calculate_linear` | دالة |
| `ثوب_فيسيون_كالك_فونك_كالكولات_نورم` | `thop.vision.calc_func.calculate_norm` | دالة |
| `ثوب_فيسيون_كالك_فونك_ل_برود` | `thop.vision.calc_func.l_prod` | دالة |
| `ثوب_وتيلس_كليفير_فورمات` | `thop.utils.clever_format` | دالة |
| `ثوب_وتيلس_كولورفول_برينت` | `thop.utils.colorful_print` | دالة |
| `ثوب_وتيلس_COLOR_GREEN` | `thop.utils.COLOR_GREEN` | ثابت |
| `ثوب_وتيلس_COLOR_RED` | `thop.utils.COLOR_RED` | ثابت |
| `ثوب_وتيلس_COLOR_يلو` | `thop.utils.COLOR_YELLOW` | ثابت |
