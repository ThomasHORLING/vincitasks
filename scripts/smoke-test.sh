
#!/usr/bin/env bash
set -euo pipefail

EXPECTED="$1"
URL="http://localhost:8000/health"

echo "========================================"
echo " SMOKE TEST"
echo "========================================"
echo "Version attendue : $EXPECTED"
echo "URL testée        : $URL"
echo ""

for i in $(seq 1 20); do
    echo "Tentative $i/20..."

    BODY=$(curl -v --max-time 5 "$URL" 2>&1) || {
        echo "ÉCHEC CURL :"
        echo "$BODY"
        echo "Nouvelle tentative dans 2 secondes..."
        sleep 2
        continue
    }

    echo "Réponse complète du serveur :"
    echo "$BODY"

    if echo "$BODY" | grep -q "\"version\":\"${EXPECTED}\""; then
        echo "SMOKE TEST RÉUSSI"
        exit 0
    fi

    echo "Version inattendue."
    exit 1
done

echo "ERREUR : l'application ne répond pas après 20 tentatives."
exit 1
