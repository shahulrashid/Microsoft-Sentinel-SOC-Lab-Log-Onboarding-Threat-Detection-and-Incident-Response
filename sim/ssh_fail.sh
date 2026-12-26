#!/usr/bin/env bash
# Failed SSH logins against this machine only.
for i in $(seq 1 12); do
  ssh -o BatchMode=yes -o StrictHostKeyChecking=no fakeuser@127.0.0.1 true 2>/dev/null || true
done
echo done
