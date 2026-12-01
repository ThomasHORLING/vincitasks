
#!/usr/bin/env bash
set -euo pipefail

EXPECTED="$1"
URL="http://localhost:8000/health"

echo "Vérification de l'application..."
echo "Version attendue : $EXPECTED"

for i in $(seq 1 20); do

  BODY=$(curl -fsS "$URL" 2>/dev/null || true)

  if [[ -n "$BODY" ]]; then
    if echo "$BODY" | grep -q "\"version\":\"${EXPECTED}\""; then
      echo "Smoke test réussi : version $EXPECTED"
      exit 0
    fi

    echo "Version inattendue : $BODY"
  fi

  echo "Application pas encore prête ($i/20)"
  sleep 2
done

echo "ERREUR : l'application ne répond pas correctement."
exit 1
