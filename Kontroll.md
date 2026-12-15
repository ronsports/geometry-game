# CI kontrollimine

| Katse | Oodatav tulemus | Tegelik tulemus | Selgitus |
|-------|-----------------|-----------------|----------|
| Korrektne programm | L\u00e4bib k\u00f5ik sammud (roheline) | L\u00e4bis k\u00f5ik sammud (roheline) | S\u00fcntaks on \u00f5ige ja programm k\u00e4ivitus ilma vigadeta (`Geometry Game is running!`). |
| S\u00fcntaksiviga | Eba\u00f5nnestub sammus *Check Python syntax* (punane) | Eba\u00f5nnestus sammus *Check Python syntax* (punane) | Pythoni kompilaator tuvastas puuduva kooloni (`SyntaxError: expected ':'`), mist\u00f5ttu programmi k\u00e4ivitamiseni (*Run application*) ei j\u00f5utud. |
| K\u00e4itusaegne viga | L\u00e4bib s\u00fcntaksikontrolli, kuid eba\u00f5nnestub sammus *Run application* (punane) | L\u00e4bis s\u00fcntaksikontrolli, eba\u00f5nnestus sammus *Run application* (punane) | Kood on grammatiliselt korrektne, kuid k\u00e4ivitamisel tekkis `ZeroDivisionError: division by zero`. |
| Loogikaviga | CI ei tuvasta viga ja l\u00e4bib k\u00f5ik sammud (roheline) | L\u00e4bis k\u00f5ik sammud (roheline) | Kood on s\u00fcntaktiliselt \u00f5ige ja ei jookse kokku, kuigi pindala arvutatakse valesti (`width + height` ehk 9 \u00f5ige 20 asemel). |

## J\u00e4reldused

1. **Milliseid vigu suudab meie CI tuvastada?**
   Meie praegune CI tuvastab **s\u00fcntaksivigu** (nt puuduvad koolonid, valed taanded) sammus `Check Python syntax` ning **k\u00e4itusaegseid vigu** (nt nulliga jagamine, olematu muutuja kasutamine) sammus `Run application`.

2. **Milliseid vigu meie CI veel ei tuvasta?**
   CI ei tuvasta **loogikavigu** \u2013 olukordi, kus programm t\u00f6\u00f6tab tehniliselt t\u00f5rgeteta, kuid v\u00e4ljastab sisuliselt vale tulemuse (nt vale matemaatiline valem).

3. **Miks on vaja \u00fcksusteste?**
   \u00dcksusteste (unit tests) on vaja selleks, et automaatselt kontrollida, kas funktsioonid tagastavad konkreetsete sisendite korral t\u00e4pselt oodatud \u00f5ige tulemuse (nt `assert area == 20`), p\u00fc\u00fcdes nii kinni ka loogikavead.