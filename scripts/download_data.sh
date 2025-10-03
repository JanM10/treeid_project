#!/usr/bin/env bash
set -e

usage() {
  echo "Uso: $0 <kaggle|gdrive> <dataset-identifier-or-url>"
  echo "Ejemplos:"
  echo "  $0 kaggle owner/dataset-name"
  echo "  $0 gdrive https://drive.google.com/uc?id=FILEID"
  exit 1
}

if [ $# -lt 2 ]; then
  usage
fi

METHOD="$1"
ARG="$2"
OUTDIR="data"
mkdir -p "${OUTDIR}"

if [ "${METHOD}" = "kaggle" ]; then
  # Requiere que hayas configurado ~/.kaggle/kaggle.json
  echo "Descargando desde Kaggle: ${ARG}"
  pip install --user kaggle || true
  kaggle datasets download -d "${ARG}" -p "${OUTDIR}" --unzip
elif [ "${METHOD}" = "gdrive" ]; then
  echo "Descargando desde Google Drive: ${ARG}"
  pip install --user gdown || true
  # ARG puede ser link compartido o id: gdown entiende ambos
  python -m gdown -O "${OUTDIR}/dataset.zip" "${ARG}" || exit 1
  unzip -o "${OUTDIR}/dataset.zip" -d "${OUTDIR}"
else
  echo "Método no soportado: ${METHOD}"
  usage
fi

echo "Descarga completa en ${OUTDIR}"
