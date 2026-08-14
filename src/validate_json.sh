#!/bin/bash

DIR="../data/idols"
VALID=true

for file in "$DIR"/*.json; do
    echo -n "Checking $file ... "

    if python3 -m json.tool < "$file" > /dev/null 2>&1; then
        echo "VALID"
    else
        echo "INVALID"
        VALID=false
    fi
done

if [ "$VALID" = true ]; then
    echo "All JSON files are valid! ✅"
else
    echo "Some JSON files are invalid. ❗"
fi
