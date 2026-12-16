# ROS 2 Humble - İki Kaplumbağa Launch Dosyası (`launch_py`)

Bu paket, ROS 2 Humble üzerinde `iki_kaplumbaga.launch.py` dosyasını kullanarak `kt1` ve `kt2` namespace'lerinde iki ayrı `turtlesim_node` simülatörü ve her biri için farklı parametrelerle çalışan `daire_param` hareket düğümlerini başlatır. Parametreler YAML dosyasından (`config/kaplumbaga_param.yaml`) okunur ve doğrusal hızlar komut satırından `hiz1` ve `hiz2` argümanlarıyla değiştirilebilir.

## Derleme ve Kurulum

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma Komutları

**Varsayılan (YAML) parametrelerle başlatma:**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

**Komut satırı argümanları (`hiz1`, `hiz2`) ile hız vererek başlatma:**
```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=3.0 hiz2:=0.5
```

**Düğüm ve topic grafiğini görüntüleme (ikinci terminalde):**
```bash
rqt_graph
```

**YAML parametresini doğrulama (ikinci terminalde):**
```bash
ros2 param get /kt2/daire_param angular_z
```

## Ekran Görüntüleri

### Adım 2 — İki Simülatör (`kt1` ve `kt2` Namespace'leri)
![Adım 2 İki Simülatör](adim2_iki_simulator.png)

### Adım 3 — Hareket Düğümleri (`daire_param` Farklı Parametrelerle)
![Adım 3 Hareket Düğümleri](adim3_hareket.png)

### Bonus (YAML Parametreleri) ve `rqt_graph` Çıktısı
![rqt_graph ve Bonus YAML Çıktısı](rqt_graph_teslim.png)