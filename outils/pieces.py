# Les pièces du jeu : décor, portes, objets et textes. Jeu et univers : DidiKaria.
# N Niko, B Blue, E Elior, A Angel, V une voix, * narration ; « @|si x » … « @|sinon » … « @|fsi » ; x : marque posée par « @|marque x »
# ================================================================ CHAPITRE 1 : le rez-de-chaussée
p=Piece("c_srv","Couloir de service",2.5,10,papier=(.40,.36,.32),tapis=(.5,.5,9.5,(.34,.14,.14)),couloir=True,amb=(.22,.21,.25))
p.porte("entree","F",0,"@1","Retourner à l'entrée",col=(.36,.17,.12))
p.porte("bureau","G",2.5,"bureau:s","Le bureau"); p.porte("musique","D",4,"musique:s","La salle de musique")
p.porte("toilette","G",6,"toilette:s","Le cabinet de toilette"); p.porte("office","D",7.5,"office:s","L'office",cond="of_ouv",refus="srv_office")
p.lampe("D",2.3); p.lampe("G",4.6); p.lampe("D",5.9); p.lampe("G",7.7)
p.mur("tableau_","D",1.3,k=0); p.mur("tableau_","G",1.3,k=1); p.mur("tableau_","D",5.2,k=2); p.mur("tableau_","G",7.1,k=0)
o=p.mur("tableau_","D",9.0,retourne=True,cond="!srv_tourne"); p.mur("tableau_","D",9.0,k=1,cond="srv_tourne")
p.obj(o,"Regarder le cadre","srv_cadre","""
@|si srv_tourne
*|Le cadre est revenu à l'endroit. C'est un portrait, avec un visage un peu flou.
N|Blue, c'est toi qui l'as retourné ?
B|Non. Et je ne l'avais jamais vu de face.
@|marque pap1
@|sinon
*|Un cadre accroché face contre le mur.
N|Il est puni ?
B|Il a toujours été comme ça. Papa dit qu'il n'y a personne dessus.
@|fsi""")
o=p.mur("console","G",8.6)
p.obj(o,"Fouiller le vide-poche","srv_console","""
*|Des boutons, un ticket de caisse, une ampoule grillée.
@|si pa_a
@|sinon
*|Et un petit papier plié. Une écriture qui hésite, à l'envers : « bonsoir ».
N|C'est un enfant qui a écrit ça ?
B|Pas moi. J'écrivais déjà bien, petit.
@|marque pa_a
@|son crayon
@|fsi""")
o=dict(x=0,z=9.2,lx=0,ly=1.3,lz=10,ry=0); met(p.S,porte_(1.1,2.1,(.36,.17,.12)),0,0,9.99,math.pi,.010)
p.obj(o,"Pousser la porte du salon","srv_salon","""
*|Fermée de l'intérieur.
B|Le salon, c'est pour tout à l'heure. J'ai préparé quelque chose.
N|Une surprise ?
B|Une photo. Fais semblant de ne pas savoir.""")
p.dit("srv_arrive","""
@|si srv_vu
@|stop
@|fsi
@|marque srv_vu
B|Le couloir de service. Le bureau, la musique, le cabinet de toilette, l'office.
N|Vous avez un couloir juste pour les pièces en trop ?
B|Papa aime bien quand il reste de la place.""")
p.dit("srv_office","""
*|La serrure est grippée. Elle n'a pas servi depuis longtemps.
B|Elior passe par la cuisine, d'habitude. Mais il a mis le buffet devant.
N|Je peux l'ouvrir. Enfin, je peux lui demander gentiment.
@|crochete office_ok""")
p.dit("office_ok","""
@|son ouvre
N|Voilà. Merci, madame.
B|Tu remercies les serrures ?
N|Seulement quand elles sont polies.
@|marque of_ouv""")

p=Piece("bureau","Le bureau d'Angel",6,5.5,h=3,papier=(.24,.30,.36),tapis=(1.5,1.5,4.5,(.18,.22,.34)),amb=(.25,.24,.28),son="s_tiroir")
p.porte("s","F",0,"c_srv:bureau","Retourner au couloir"); p.lustre(0,2.6,.8); p.lampe("G",4.6,.7)
o=p.pose("bureau_m",0,4.55,math.pi); p.pose("fauteuil_m",0,5.4,math.pi); p.bougie(.60,.79,4.25)
p.obj(o,"Regarder le bureau","bur_bureau","""
*|Un sous-main, un encrier, une liste écrite très vite.
*|« Dire bonsoir. Sourire. Ne pas parler des cadenas. »
N|Il s'est préparé. Lui aussi, il s'est préparé.
B|Il a répété toute l'après-midi. On l'entendait à travers le mur.""")
o2=dict(o,x=o["x"]-.62,lx=o["lx"]-.62,ly=.45)
p.obj(o2,"Ouvrir le tiroir à cadran","bur_tiroir","""
@|si lettre
*|La lettre d'Elior est toujours là. Niko la relit sans le dire.
*|« Tu as ri au deuxième morceau. Il pleuvait. Tout le monde s'est retourné. »
@|stop
@|fsi
*|Un tiroir à trois cadrans. Dessous, une étiquette : « Compte ceux qui te regardent. »
*|« Le couloir, la musique, ici. Dans cet ordre. »
N|Qui met une énigme sur ses chaussettes ?
B|Quelqu'un qui oublie ses codes et ses chaussettes.
@|code 3 432 bur_tir_ok bur_tir_ko""")
p.dit("bur_tir_ko","""
@|son accroche
*|Le tiroir ne bouge pas.
N|Trois chiffres. Des gens qui regardent… Il y en a, des gens, sur vos murs.""")
p.dit("bur_tir_ok","""
@|son tiroir
*|Le tiroir s'ouvre. Il contient une seule lettre, dépliée mille fois.
*|« Angel. Tu as ri au deuxième morceau. Il pleuvait, le piano était faux. »
*|« Tout le monde s'est retourné. Moi aussi. Elior. »
N|C'est une lettre d'amour. On n'aurait pas dû la lire.
B|Non. Mais maintenant on sait quel soir.
@|marque lettre
@|marque srv_tourne
@|son crayon""")
o=p.mur("livres_m","G",3.3)
p.obj(o,"Lire les dos des livres","bur_livres","""
*|« Serrures et secrets ». « Le miroir sans tain ». « Soigner les vieilles maisons ».
*|« Parler aux murs, tome 1 ». Il n'y a pas de tome 2.
N|Il l'a rendu à la bibliothèque ?
B|On a notre bibliothèque. Il est peut-être là-haut.""")
o=p.mur("livres_m","D",3.6)
p.obj(o,"Prendre le registre du temps","bur_meteo","""
*|Un registre. Angel y note le temps qu'il fait, tous les soirs.
*|« 14 mars : pluie. 2 juin : pluie. 21 novembre : gel. »
N|Tous les soirs ? Depuis combien de temps ?
B|Depuis avant moi. Il dit que c'est pour les toits.
@|marque meteo
@|son crayon""")
o=p.mur("globe","D",1.6)
p.obj(o,"Faire tourner le globe","bur_globe","""
*|Le globe tourne sans bruit. Quelqu'un a entouré la maison au crayon.
N|Il a entouré sa propre maison. Sur un globe.
B|Il ne sortait pas beaucoup, avant Elior.""")
o=p.mur("fenetre","A",-1.9,rec=.01); p.lune("A",-1.9)
p.obj(o,"Regarder dehors","bur_fenetre","""
*|La pluie, les graviers, le portail fermé.
*|Dans la vitre, le reflet de la pièce. Il y a Niko, il y a Blue.
@|peur niko 1.5
*|Et la porte, derrière eux, qui se referme tout doucement.
@|son grince""")
o=p.mur("panier","A",1.75,plein=False)
p.obj(o,"Fouiller la corbeille","bur_corbeille","""
@|si pa_b
*|Des brouillons froissés. Rien d'autre.
@|sinon
*|Des brouillons de bienvenue. « Cher Niko ». « Niko, donc ». « Bonsoir, serrurier ».
*|Au milieu, un petit papier. L'écriture qui hésite : « entre tu vas prendre froid ».
N|C'est ce qu'Elior m'a dit en arrivant. Mot pour mot.
B|… Il devait s'entraîner, lui aussi.
@|marque pa_b
@|son crayon
@|fsi""")
p.mur("tableau_","G",1.4,k=2); p.mur("tableau_","F",2.0,k=0)

p=Piece("musique","La salle de musique",7,6,h=3.4,papier=(.44,.30,.30),tapis=(2,1.5,5,(.38,.12,.15)),son="s_piano",amb=(.25,.23,.26))
p.porte("s","F",-2,"c_srv:musique","Retourner au couloir"); p.lustre(0,3,.9); p.lampe("D",4.9,.7)
o=p.mur("piano_m","A",.3); 
p.obj(o,"S'asseoir au piano","mus_piano","""
@|si piano_ok
*|Le petit volet du piano est ouvert. Il n'y a plus rien dedans.
@|stop
@|fsi
*|Un piano droit. Sur le côté, un petit volet de bois, sans poignée ni serrure.
N|Une serrure qui se chante. J'en ai entendu parler. Je n'y croyais pas.
@|si part_a
@|si part_b
*|Les deux moitiés de la partition, bout à bout : « mi, sol, la, sol, do ».
@|fsi
@|fsi
@|piano 35651 mus_piano_ok""")
p.dit("mus_piano_ok","""
@|son ouvre
*|Le volet s'ouvre tout seul. Une clé minuscule attend sur un coussin de velours.
N|Une clé pour un cadenas, dans une serrure qui chante, dans un piano.
N|Je crois que je l'aime bien, ton père.
B|C'est drôle, cet air.
N|C'est celui que tu fredonnes tout le temps.
B|Je ne fredonne pas.
@|marque piano_ok
@|marque petite
@|son cles
~|1.2
@|son piano
@|peur niko 3
*|Une touche s'enfonce, toute seule. La note qui manquait à la fin.
B|Le bois travaille.
N|Le bois joue juste.""")
o2=dict(o,x=o["x"]-1.25,lx=o["lx"]-.8,ly=.5)
p.obj(o2,"Ouvrir le tabouret","mus_tabouret","""
*|Sous l'assise, des partitions. L'une d'elles est déchirée en deux.
*|Il reste le début : « mi, sol, la… ». Le titre a été gratté.
@|si part_b
N|La fin était dans le livre de recettes. « Sol, do. »
@|sinon
N|Il manque la fin. Forcément.
B|Elior garde tous les papiers pour écrire ses listes de courses au dos.
@|fsi
@|marque part_a
@|son crayon""")
o=p.mur("harpe","D",2.0,cond="!harpe_nue"); p.mur("harpe","D",2.0,cond="harpe_nue",drap=False)
p.obj(o,"Soulever le drap","mus_harpe","""
@|si harpe_nue
*|Une harpe dorée. Une corde vibre encore un peu.
N|On ne l'a pas touchée, là. Hein ?
@|sinon
N|Une grande forme sous un drap blanc. Dans le noir. Évidemment.
B|C'est une harpe.
N|C'est ce que disent toutes les harpes.
@|marque harpe_nue
@|son bois
*|C'est une harpe.
@|fsi""")
o=p.mur("canape","G",3.4)
p.obj(o,"Regarder sous les coussins","mus_canape","""
@|si pa_c
*|Des miettes, un bouton de manchette. Rien de plus.
@|sinon
*|Des miettes, un bouton de manchette, et un petit papier.
*|« ça m'agace toute la soirée ». L'écriture est à l'envers.
@|peur niko 1.8
N|J'ai dit ça tout à l'heure. Devant l'horloge. Enfin, presque ça.
B|Tu l'as dit fort. Tout le monde a entendu.
@|marque pa_c
@|son crayon
@|fsi""")
o=p.mur("commode","G",5.1,n=2)
p.obj(o,"Feuilleter les programmes","mus_prog","""
*|Trois programmes de concert, gardés dans une enveloppe.
*|« 14 mars. Deux morceaux pour piano seul. »
*|« 2 juin. Un seul morceau, le second étant annulé. »
*|« 21 novembre. Deux morceaux. Venez couverts, il gèle. »
N|Ils y sont allés trois fois ?
B|Ils se sont rencontrés à l'un des trois. Ils ne sont jamais d'accord sur lequel.
@|marque prog
@|son crayon""")
o=p.mur("console","D",4.0,vase=False)
p.obj(o,"Arrêter le métronome","mus_metro","""
@|son tic
~|.5
@|son tac
~|.5
@|son tic
*|Un métronome bat la mesure. Personne ne l'a remonté.
@|si metro
N|Il est reparti. Je l'avais arrêté. Je l'avais arrêté, Blue.
@|sinon
*|Niko l'arrête du bout du doigt.
@|marque metro
@|fsi""")
p.mur("tableau_","F",.6,k=0); p.mur("tableau_","G",1.4,k=1); p.mur("tableau_","A",-2.3,k=2); p.mur("fenetre","A",2.5,rec=.01); p.lune("A",2.5)

p=Piece("toilette","Cabinet de toilette",3.5,4,papier=("faience",(.62,.68,.70)),bas=("faience",(.44,.54,.58)),sol=("carrelage",(.66,.66,.68)),lam=(.90,.80,.66),son="s_eau")
p.porte("s","F",0,"c_srv:toilette","Retourner au couloir"); p.lampe("G",2.6)
o=p.mur("lavabo","D",2.0); p.mur("glace","D",2.0,rec=.01)
p.obj(o,"Se regarder dans la glace","toi_glace","""
N|Respire. Tu cherches une clé. C'est ton métier.
@|si toi_vu
*|Le reflet a une seconde de retard. Ou c'est la fatigue.
@|peur niko 2
@|sinon
*|Dans la glace, la brûlure est au bras droit. Dans la vraie vie, au gauche.
N|Un miroir, ça se trompe toujours du même côté.
@|marque toi_vu
@|fsi""")
o=p.mur("cuvette","A",-.9)
p.obj(o,"Tirer la chasse","toi_wc","""
@|son eau
*|Les tuyaux grondent dans toute la maison.
*|Très loin, à l'étage, quelque chose tape trois coups dans la tuyauterie.
N|Elle répond, votre plomberie ?
B|Elle est vieille.""")
o=p.mur("pharmacie","G",1.5,rec=.01)
p.obj(o,"Ouvrir l'armoire à pharmacie","toi_pharma","""
*|Des pansements, du sirop, trois brosses à dents et une paire de lunettes.
N|Elles sont à qui, les lunettes ?
B|Pas à moi.
N|Il y a « Blue » écrit dessus.
B|C'est un autre Blue.""")
o=p.mur("panier","A",.9)
p.obj(o,"Fouiller le panier à linge","toi_panier","""
@|si pa_d
*|Des serviettes. Encore des serviettes.
@|sinon
*|Des serviettes propres. Au fond, un petit papier humide.
*|« je croyais que c'était vous ». Les lettres sont à l'envers.
N|C'est moi, ça. Dans l'entrée, quand la porte s'est ouverte.
@|marque pa_d
@|son crayon
@|fsi""")

p=Piece("office","L'office",5,5,papier=(.52,.46,.34),sol=("carrelage",(.60,.54,.48)),lam=(.95,.74,.46),son="s_vaisselle",amb=(.25,.24,.26))
p.porte("s","F",-1,"c_srv:office","Retourner au couloir"); p.lustre(0,2.4,.8,5.5)
o=p.mur("etagere","A",-1.2,quoi="bocaux")
p.obj(o,"Lire les étiquettes des bocaux","off_bocaux","""
*|« Prunes ». « Cornichons ». « Ne pas ouvrir ». « Prunes, encore ».
N|Il y a quoi dans « Ne pas ouvrir » ?
B|Des prunes. Elior en a honte.""")
o=p.mur("etagere","G",3.0,quoi="caisses")
p.obj(o,"Regarder derrière les caisses","off_caisses","""
@|si pa_e
*|Des caisses vides et une toile d'araignée très bien tenue.
@|sinon
*|Derrière une caisse, un petit papier. « arrête de goûter ».
N|Elior a crié ça tout à l'heure, dans la cuisine.
*|Niko passe le pouce sur les lettres. L'encre n'est pas sèche.
N|Très tout à l'heure.
@|peur niko 1.6
@|marque pa_e
@|son crayon
@|fsi""")
o=p.mur("table","D",3.2,quoi="cuisine")
p.obj(o,"Ouvrir le livre de recettes","off_recettes","""
*|Le livre de recettes d'Elior. Une page sur deux est une liste de courses.
*|Au dos de « Tarte aux prunes », la fin d'une partition : « … sol, do ».
@|si part_a
N|La fin du morceau. « Mi, sol, la, sol, do. »
@|sinon
N|Le début est resté quelque part. Une partition, ça se range près d'un piano.
@|fsi
@|marque part_b
@|son crayon""")
o=p.mur("sonnettes","D",1.2,rec=.01)
p.obj(o,"Regarder les sonnettes","off_sonnettes","""
*|Six sonnettes, une par pièce. « Salon ». « Musique ». « Bureau ».
*|« Est ». « Ouest ». La dernière étiquette a été arrachée.
@|si sonne
@|son cloche
@|peur niko 3
*|La sixième sonnette tinte.
N|Ça sonne d'où ?
B|De nulle part. Le fil est coupé, regarde.
@|sinon
@|marque sonne
@|fsi""")
o=p.mur("monteplats","A",1.4,rec=.01)
p.obj(o,"Ouvrir le monte-plats","off_monte","""
*|Un monte-plats. La corde monte dans le noir, vers les deux ailes.
N|Petit, tu montais dedans ?
B|Une fois. Elior m'a cherché deux heures.
B|Il paraît que je parlais à quelqu'un, là-dedans.""")
o=p.pose("panier",.4,2.3,0,plein=True)
p.obj(o,"Regarder le livre de cave","off_cave","""
*|Le livre de cave. Une bouteille notée chaque année, le 14 mars.
*|Toujours la même phrase, de la main d'Elior : « C'était ce soir-là. »
N|Il est sûr de lui.
B|Papa dit que c'était en juin.
@|marque livre14
@|son crayon""")

# --- la porte de la cave et ses deux cadenas
dit("cad_porte","""
@|si cad
@|sinon
*|La clé tourne. La porte ne bouge pas.
N|Il y a deux cadenas. En plus de la serrure.
B|Ah. Oui. Elior en a mis un pour que papa arrête de ranger des livres à la cave.
B|Et papa en a mis un pour qu'Elior arrête de ranger la cave.
N|C'est la plus belle histoire d'amour que j'aie jamais entendue.
B|Le couloir de service est au fond de l'entrée. Ils notent tout, là-bas.
@|marque cad
@|fsi
>cad_el !cad_e|Le cadenas d'Elior
>cad_an !cad_a|Le cadenas d'Angel
>-|Plus tard""")
dit("cad_el","""
*|Quatre chiffres. Une gravure, à l'arrière : « Le soir où tu as ri. »
@|code 4 1403 cad_el_ok cad_el_ko""")
dit("cad_el_ko","""
@|son accroche
N|Non. C'est une date. Un jour, un mois. Il faut savoir lequel.""")
dit("cad_el_ok","""
@|son ouvre
*|Le cadenas d'Elior s'ouvre. Il est tiède, comme s'il avait servi hier.
N|Le quatorze mars. Il pleuvait, et il y avait un deuxième morceau.
@|marque cad_e
@|saute cad_fin""")
dit("cad_an","""
*|Un cadenas minuscule, très compliqué. Gravé dessus : « Demande au piano. »
@|si petite
@|son cles
@|son ouvre
*|La petite clé entre du premier coup.
N|Quatorze gorges pour une cave à vin. Ton père est un artiste.
@|marque cad_a
@|saute cad_fin
@|sinon
N|Sans la clé, j'en ai pour la nuit. Il a mis des pièges, regarde. Il s'est amusé.
@|fsi""")
dit("cad_fin","""
@|si cad_e
@|si cad_a
N|Et voilà. Plus rien entre nous et le vin.
B|Tu dis ça comme si c'était dangereux.
@|marque cad_ok
@|fsi
@|fsi""")
# --- discussions du chapitre 1
dit("disc_elior","""
@|regarde elior niko
E|Alors, cette clé ?
>de_cad cad|Votre cadenas
>de_mars|Le concert
>de_blue|Blue
>de_off !of_ouv|L'office
>-|Je continue""")
dit("de_cad","""
E|Ah. Le mien ou le sien ?
N|Le vôtre. Le tien.
E|C'est une date. Celle du soir où il a ri. Demande-lui, il te dira juin.
E|Il se trompe. En juin, il n'y a eu qu'un morceau.""")
dit("de_mars","""
E|Un concert très ennuyeux. Il pleuvait, le piano était faux.
E|Au milieu du deuxième morceau, quelqu'un a éclaté de rire derrière moi.
N|C'était lui.
E|C'était lui. J'ai gardé tous les programmes. Il a gardé la lettre.""")
dit("de_blue","""
E|Il parle de toi depuis des mois. Enfin, il dit « ça va » d'une autre façon.
N|C'est bien ou c'est grave ?
E|Goûte la sauce, au lieu de poser des questions.""")
dit("de_off","""
E|La serrure est morte et j'ai poussé le buffet devant la porte de la cuisine.
E|Si tu l'ouvres par le couloir, je te nomme héritier.""")
dit("disc_angel","""
@|regarde angel niko
A|Tu cherches.
N|Je cherche.
>da_cad cad|Votre cadenas
>da_oeil|Votre œil
>da_portrait srv_vu|Le portrait retourné
>da_tiroir !lettre|Le tiroir à cadran
>-|Je vous laisse""")
dit("da_cad","""
A|Il n'a qu'une clé. Elle est en lieu sûr.
N|Où ?
A|J'ai demandé au piano de la garder. Il ne la rend que si on chante juste.
N|C'est… C'est très beau, en fait.
A|Merci. Elior trouve ça ridicule.""")
dit("da_oeil","""
N|Il voit quoi, votre œil ? Celui de gauche ?
A|Ce qui reste, quand on est parti. Des traces.
N|Et là, vous voyez quoi ?
@|son focus
*|Angel regarde Niko, puis un point juste derrière lui.
A|Rien. Il se fait vieux.
@|peur niko 2""")
dit("da_portrait","""
N|Le cadre retourné, dans le couloir. C'est qui ?
A|Personne.
N|Alors pourquoi le garder ?
@|son vaisselle
A|Tu poses de bonnes questions. C'est fatigant.""")
dit("da_tiroir","""
A|Le tiroir ? Il suffit de compter ceux qui te regardent.
N|Les portraits ?
A|Seulement ceux qui te regardent. Le couloir, la musique, le bureau.
A|Celui qui boude ne compte pas.""")
# --- demander à Blue
dit("aide_1","""
@|cam blue
@|regarde blue niko
@|si E2
B|La clé était dans la soupière. Le buffet est au fond de la salle à manger.
@|stop
@|fsi
@|si E3
B|Un tic-tac, tu as dit ? L'horloge de l'entrée.
@|stop
@|fsi
@|si E4
B|Le coffre de l'horloge. Vas-y, je ne regarde pas.
@|stop
@|fsi
@|si cad_ok
B|La cave est ouverte. Après toi.
@|stop
@|fsi
@|si !cad
B|On a la clé. La porte de la cave est dans le couloir de la cuisine.
@|stop
@|fsi
@|si !cad_a
@|si petite
B|Tu as la petite clé du piano. Essaie-la sur le cadenas de papa.
@|stop
@|fsi
@|si !part_a
B|« Demande au piano. » Il y a toujours des partitions dans le tabouret.
@|stop
@|fsi
@|si !part_b
B|Elior écrit ses recettes au dos de tout. Même des partitions. Va voir à l'office.
@|stop
@|fsi
B|Tu as tout le morceau. Joue-le.
@|stop
@|fsi
@|si !lettre
B|Le soir où papa a ri… Elior lui avait écrit. Papa garde ses lettres au bureau.
@|stop
@|fsi
@|si !prog
B|Il pleuvait, et il y avait un deuxième morceau. Les programmes sont à la musique.
@|stop
@|fsi
@|si !meteo
B|Papa note le temps qu'il fait. Un registre, dans son bureau.
@|stop
@|fsi
B|Il pleuvait, et il y a eu deux morceaux. Un seul des trois soirs va.""")
exec(open(os.path.join(R,"outils/pieces2.py")).read())
