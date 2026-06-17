def list_python_processes():
    """Return a list of dicts for active Python/uvicorn-related processes.

    This function imports psutil lazily and returns an empty list if psutil
    is not available so it won't break application startup.
    """
    try:
        import psutil
    except Exception:
        return []

    procs = []
    for p in psutil.process_iter(["pid", "name", "cmdline", "create_time"]):
        try:
            info = p.info
            name = (info.get("name") or "").lower()
            cmd = " ".join(info.get("cmdline") or [])
            if (
                "python" in name
                or "pythonw" in name
                or "uvicorn" in name
                or "uvicorn" in cmd
            ):
                procs.append({
                    "pid": info.get("pid"),
                    "name": info.get("name"),
                    "cmdline": info.get("cmdline") or [],
                    "start": info.get("create_time"),
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return procs
