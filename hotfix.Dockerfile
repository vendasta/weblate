# Build-only branch: the image running in demo and prod (built 2024-11-06 from 47c1b7d)
# plus the one-file fix from PR #948, so nothing else changes.
FROM gcr.io/repcore-prod/weblate:3ec930b4-f3a6-4294-a468-ee4f77662f59
COPY weblate/machinery/googlev3.py /usr/src/weblate/machinery/googlev3.py
