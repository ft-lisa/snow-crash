On cherche toujours le mot de passe de l'user flag01:

```bash
cat /etc/passwd | grep flag01
```
--> On obtient :
```bash
flag01:42hDRfypTqqnw:3001:3001::/home/flag/flag01:/bin/bash
```

**42hDRfypTqqnw** est donc le mot de passe hash en DES Unix.

--> On va utiliser John the Ripper afin de decrypter ce mot de passe:

Sur notre machine:

```bash
make
```
--> On colle ensuite **42hDRfypTqqnw**

--> On obtient le mot de passe de flag01 (abcdefg)

```bash
getflag
```

--> On a le flag !