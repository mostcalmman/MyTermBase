TARGET=$1

if [ -z "$TARGET" ]; then
    echo "Usage: $0 <target_directory>"
    exit 1
fi

OUTPUT_DIR="./merged"

mkdir -p "$OUTPUT_DIR"

OUTPUT_FILE="$OUTPUT_DIR/$TARGET""_merged.csv"

> "$OUTPUT_FILE"

FIRST_FILE=true

for file in ./"$TARGET"/*; do
    if [ -f "$file" ]; then
        if [ "$FIRST_FILE" = true ]; then
            # keep header
            cat "$file" >> "$OUTPUT_FILE"
            FIRST_FILE=false
        else
            # skip header
            tail -n +2 "$file" >> "$OUTPUT_FILE"
        fi
    fi
done

echo "Complete: $TARGET_$OUTPUT_FILE"
