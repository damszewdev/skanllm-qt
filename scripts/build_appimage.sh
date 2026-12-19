#!/bin/sh
set -eu

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
image=skanllm-appimage-builder

backend=${SKANLLM_BACKEND:-}
if [ -z "$backend" ]; then
	for candidate in "$root/backend" "$root/../skanLLM" "$root/../skanllm"; do
		if [ -f "$candidate/pyproject.toml" ] && grep -q '^name = "skanllm"' "$candidate/pyproject.toml"; then
			backend=$candidate
			break
		fi
	done
fi
if [ -z "$backend" ] || [ ! -f "$backend/pyproject.toml" ]; then
	echo "Nie znaleziono repozytorium backendu skanllm. Ustaw SKANLLM_BACKEND=/sciezka/do/skanllm." >&2
	exit 1
fi
backend=$(CDPATH= cd -- "$backend" && pwd)

podman build --platform linux/amd64 \
	-f "$root/packaging/Containerfile" -t "$image" "$root"
case "$backend" in
	"$root"/*)
		container_backend="/workspace/${backend#"$root"/}"
		podman run --rm \
			--platform linux/amd64 \
			--security-opt label=disable \
			-e APPIMAGE_EXTRACT_AND_RUN=1 \
			-e "SKANLLM_BACKEND=$container_backend" \
			-v "$root:/workspace" \
			-w /workspace \
			"$image" \
			sh scripts/build_appimage_in_container.sh
		;;
	*)
		podman run --rm \
			--platform linux/amd64 \
			--security-opt label=disable \
			-e APPIMAGE_EXTRACT_AND_RUN=1 \
			-e SKANLLM_BACKEND=/backend \
			-v "$root:/workspace" \
			-v "$backend:/backend" \
			-w /workspace \
			"$image" \
			sh scripts/build_appimage_in_container.sh
		;;
esac
