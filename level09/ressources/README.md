```bash
ls
```

On constate un fichier token avec ce qui semble etre un mdp cryte, ainsi qu'un programme qui ne peut pas etre vu avec ltrace (car ptrace).

Si on fais des tests, on remarque que:

```bash
./level09 abca
--> Donne aced
```

En fait, ce programme decale le caractere du nombre de caracteres avant lui. Nous savons donc comment fonctionne l'algorithme, plus qu'a decrypter le token.

--> Le token possede des caracteres non printable, on va donc l'afficher en hexa:

```bash
hexdump -C token
```

--> On copie les valeurs hexadecimales:
``66 34 6b 6d 6d 36 70 7c 3d 82 7f 70 82 6e 83 82 44 42 83 44 75 7b 7f 8c 89 0a``


Afin de decoder ces valeurs et d'avoir notre mot de passe, on a fait un script decrypt.py, on va donc passer nos valeurs dans ce script:

```bash
python decrypt.py 66 34 6b 6d 6d 36 70 7c  3d 82 7f 70 82 6e 83 82 44 42 83 44 75 7b 7f 8c 89 0a
```

--> On obtient notre mot de passe: ``f3iji1ju5yuevaus41q1afiuq``

```bash
su flag09
f3iji1ju5yuevaus41q1afiuq

getflag
```
--> On a notre flag !