# Parking Occupancy Counter

Проект на Python + OpenCV: подсчёт свободных мест на парковке по видео.

## Файлы
- `calibrate_roi.py` — разметка парковочных мест на кадре (ЛКМ добавить, ПКМ удалить).
- `main_parking_counter.py` — обработка видео и подсчёт свободных мест.
- `CarParkPos.pkl` — сохранённые координаты мест.
- `carpark.mp4`, `carparkimg.jpg` — тестовые данные.

## Запуск
```bash
pip install opencv-python cvzone
python main_parking_counter.py
