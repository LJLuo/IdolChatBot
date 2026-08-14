#!/bin/bash

DATE=$(date +%Y%m%d_%H%M%S)

SOURCE_DIR="../data/idols"
BACKUP_DIR="../backups/idols_$DATE"

mkdir -p "$BACKUP_DIR"
cp -r "$SOURCE_DIR"/* "$BACKUP_DIR"

echo "Backup completed at $DATE → Saved to $BACKUP_DIR"
