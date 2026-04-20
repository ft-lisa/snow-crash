Premier reflexe:

```bash
ls
```

--> On voit un fichier **level02.pcap**. On decide de le copier sur notre machine:

```bash
scp -P 4241 level02@localhost:/home/user/level02/level02.pcap /home/kbaridon/goinfre
```

--> On ajoute les permissions de read ce fichier (chmod ...)
--> On ouvre ce fichier avec Wireshark.
--> Clic droit sur une ligne: Follow --> TCP Stream

--> On obtient le mot de passe ft_wandr...NDRel.L0L

``.`` = caractere d'avant supprime, on obtient donc: ft_waNDReL0L


```bash
su flag02
ft_waNDReL0L
getflag
```

