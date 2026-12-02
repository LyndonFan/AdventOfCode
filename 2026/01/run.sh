#!/bin/bash

set -eo pipefail

usage () {
    cat <<EOF
Solve 2026 Q1 for part a or b
$0 [-a,--a,--b,-b] [file]
    -help, --help: show this text
    -a, --a: solve part a (product of 3 most common IDs)
    -b, --b: solve part b (product of 3 least common IDs)
EOF
}

file=$2

case $1 in
    --a|-a)
        flag=a
        ;;
    --b|-b)
        flag=b
        ;;
    --help|-help)
        usage
        exit 0
        ;;
    *)
        echo "unrecognised or missing input $1" >&2
        usage
        exit 1
        ;;
esac

if [[ ! -f $file ]]; then
    echo "cannot find file $file" >&2
    exit 1
fi

tmp=$(mktemp)
if [[ $flag == "a" ]]; then
    sort $file | uniq -c | sort -n -r | head -n 3 &> "$tmp"
else
    sort $file | uniq -c | sort -n | head -n 3 &> "$tmp"
fi

sed -iE "s/^\s+//g" "$tmp"
expr=$(grep -Eo '[0-9]+$' "$tmp" | tr '\n' '*' | sed -E 's/\*$//g')

echo $(( $expr ))

rm "$tmp"
