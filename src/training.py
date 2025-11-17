"""Rutinas para entrenar el detector de fracturas."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from utils.helpers import MissingDependencyError, ensure_dir, timestamp_slug


def _import_yolo():
	try:
		from ultralytics import YOLO  # type: ignore
	except ModuleNotFoundError as exc:  # pragma: no cover - validación en tiempo de import
		raise MissingDependencyError(
			"Ultralytics no está instalado. Ejecuta 'pip install ultralytics' o usa requirements.txt"
		) from exc
	return YOLO


@dataclass
class TrainingConfig:
	data_yaml: Path | str = Path("data/raw/data.yaml")
	model_variant: str = "yolov8n.pt"
	epochs: int = 50
	imgsz: int = 640
	batch: int = 16
	device: str = "cpu"
	project_dir: Path | str = Path("models/cnn")
	experiment_name: Optional[str] = None
	lr0: Optional[float] = None
	patience: int = 20
	cache: bool | str = False
	pretrained_weights: Optional[Path | str] = None
	export_path: Path | str = Path("models/fracture_detector.pt")


def train_detector(config: TrainingConfig) -> Path:
	YOLO = _import_yolo()

	project_dir = ensure_dir(config.project_dir)
	experiment = config.experiment_name or timestamp_slug("fracture-detector")
	model_source = config.pretrained_weights or config.model_variant

	model = YOLO(model_source)
	results = model.train(
		data=str(config.data_yaml),
		epochs=config.epochs,
		imgsz=config.imgsz,
		batch=config.batch,
		device=config.device,
		project=str(project_dir),
		name=experiment,
		patience=config.patience,
		cache=config.cache,
		lr0=config.lr0,
	)

	best_weights = Path(results.save_dir) / "weights" / "best.pt"
	if not best_weights.exists():
		raise FileNotFoundError("No se encontró el archivo best.pt tras el entrenamiento")

	export_path = Path(config.export_path)
	export_path.parent.mkdir(parents=True, exist_ok=True)
	export_path.write_bytes(best_weights.read_bytes())
	return export_path


if __name__ == "__main__":  # pragma: no cover - utilidad directa
	cfg = TrainingConfig()
	output = train_detector(cfg)
	print(f"Modelo guardado en {output}")
