# مكتبة noisereduce للغة APL

مكتبة noisereduce للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `noisereduce`.

## التثبيت

```
عمار مكتبة تحميل noisereduce
```

أو من داخل مشروعك:

```apl
استورد noisereduce
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `noisereduce`، فلازم تكون متسطبة:

```
pip install noisereduce
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نويسيريدوك_بلوتينج_بلوت_إحصاءات_اند_صفّي` | `noisereduce.plotting.plot_statistics_and_filter` | دالة |
| `نويسيريدوك_بلوتينج_بلوت_ريدوكتيون_ستيبس` | `noisereduce.plotting.plot_reduction_steps` | دالة |
| `نويسيريدوك_بلوتينج_بلوت_سبيكتروجرام` | `noisereduce.plotting.plot_spectrogram` | دالة |
| `نويسيريدوك_تورتشجات_تورتشجات_تورتش_جات` | `noisereduce.torchgate.torchgate.TorchGate` | دالة |
| `نويسيريدوك_تورتشجات_تورتشجات_تورتش_جات_فوروارد` | `noisereduce.torchgate.torchgate.TorchGate.forward` | دالة |
| `نويسيريدوك_تورتشجات_وتيلس_امب_إلى_دب` | `noisereduce.torchgate.utils.amp_to_db` | دالة |
| `نويسيريدوك_تورتشجات_وتيلس_تيمبيراتور_سيجمويد` | `noisereduce.torchgate.utils.temperature_sigmoid` | دالة |
| `نويسيريدوك_تورتشجات_وتيلس_لينسباك` | `noisereduce.torchgate.utils.linspace` | دالة |
| `نويسيريدوك_جينيرات_نويس_باند_ليميتيد_نويس` | `noisereduce.generate_noise.band_limited_noise` | دالة |
| `نويسيريدوك_جينيرات_نويس_فتنويس` | `noisereduce.generate_noise.fftnoise` | دالة |
| `نويسيريدوك_سبيكترالجات_أساس_سبيكترال_جات` | `noisereduce.spectralgate.base.SpectralGate` | دالة |
| `نويسيريدوك_سبيكترالجات_أساس_سبيكترال_جات_جلب_تراسيس` | `noisereduce.spectralgate.base.SpectralGate.get_traces` | دالة |
| `نويسيريدوك_سبيكترالجات_أساس_سبيكترال_جات_صفّي_مقطع` | `noisereduce.spectralgate.base.SpectralGate.filter_chunk` | دالة |
| `نويسيريدوك_سبيكترالجات_ستاتيوناري_سبيكترال_جات_ستاتيوناري` | `noisereduce.spectralgate.stationary.SpectralGateStationary` | دالة |
| `نويسيريدوك_سبيكترالجات_ستاتيوناري_سبيكترال_جات_ستاتيوناري_سبيكترال_جاتينج_ستاتيوناري` | `noisereduce.spectralgate.stationary.SpectralGateStationary.spectral_gating_stationary` | دالة |
| `نويسيريدوك_سبيكترالجات_ستريميد_تورتش_جات_ستريميد_تورتش_جات` | `noisereduce.spectralgate.streamed_torch_gate.StreamedTorchGate` | دالة |
| `نويسيريدوك_سبيكترالجات_نونستاتيوناري_جلب_وقت_سموثيد_ريبريسينتاتيون` | `noisereduce.spectralgate.nonstationary.get_time_smoothed_representation` | دالة |
| `نويسيريدوك_سبيكترالجات_نونستاتيوناري_سبيكترال_جات_نون_ستاتيوناري` | `noisereduce.spectralgate.nonstationary.SpectralGateNonStationary` | دالة |
| `نويسيريدوك_سبيكترالجات_نونستاتيوناري_سبيكترال_جات_نون_ستاتيوناري_سبيكترال_جاتينج_نونستاتيوناري` | `noisereduce.spectralgate.nonstationary.SpectralGateNonStationary.spectral_gating_nonstationary` | دالة |
| `نويسيريدوك_سبيكترالجات_وتيلس_سيجمويد` | `noisereduce.spectralgate.utils.sigmoid` | دالة |
| `نويسيريدوك_نويسيريدوك_ريدوك_نويس` | `noisereduce.noisereduce.reduce_noise` | دالة |
| `نويسيريدوك_وتيلس_صحيح_16_إلى_عشري_32` | `noisereduce.utils.int16_to_float32` | دالة |
| `نويسيريدوك_وتيلس_عشري_32_إلى_صحيح_16` | `noisereduce.utils.float32_to_int16` | دالة |
| `نويسيريدوك_سبيكترالجات_TORCH_افيلابل` | `noisereduce.spectralgate.TORCH_AVAILABLE` | ثابت |
| `نويسيريدوك_نويسيريدوك_TORCH_افيلابل` | `noisereduce.noisereduce.TORCH_AVAILABLE` | ثابت |
