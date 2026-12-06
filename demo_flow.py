"""Editable UI defaults only; this repository never trains a model."""
DEMO_SECONDS = (30, 60)
TRAIN_CONFIG = {'epochs': 30, 'batch_size': 32, 'device': 'auto', 'lr': 0.0001, 'coral_weight': 0.05, 'steps_per_epoch': 64, 'source_per_patient': 64, 'validation_per_patient': 32, 'seed': 2026, 'split_seed': 42, 'coral_warmup_epochs': 5, 'coral_ramp_epochs': 10, 'ema_alpha': 0.9, 'scheduler_step': 5, 'scheduler_gamma': 0.9}
