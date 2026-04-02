from __future__ import annotations


def build_progress_hook(presenter):
    def _hook(data: dict) -> None:
        status = data.get("status")
        filename = data.get("filename") or data.get("info_dict", {}).get("title", "unknown")
        if status == "downloading":
            downloaded = data.get("downloaded_bytes") or 0
            total = data.get("total_bytes") or data.get("total_bytes_estimate") or 0
            presenter.progress(f"downloading {filename}: {downloaded}/{total} bytes")
        elif status == "finished":
            presenter.progress(f"finished download: {filename}")

    return _hook
