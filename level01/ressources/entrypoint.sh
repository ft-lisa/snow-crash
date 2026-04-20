#!/bin/bash
echo "=== John the Ripper - CTF Helper ==="
echo "Colle ta ligne /etc/passwd ici :"
read -r LINE

echo "$LINE" > /tmp/hash.txt

echo ""
echo "Lancement du crack avec rockyou..."
john /tmp/hash.txt --wordlist=/usr/share/john/password.lst

echo ""
echo "=== Résultat ==="
john --show /tmp/hash.txt