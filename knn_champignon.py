import sys
import math
from functools import cmp_to_key

## Question 1 - transforme une chaîne de caractères représentant un champignon,
## en une liste représentant un champignon et la retourne
## exemple : charger_champignon("x,y,g,t,n,f,c,b,w,t,b,s,s,p,p,p,w,o,p,k,y,d,e") ->['x','y','g','t','n','f','c','b','w','t','b','s','s','p','p','p','w','o','p','k','y','d','e']
##
def charger_champignon(chaine_champignon)->list:
    """onction charger_champignon dans le fichier knn_champignon.py, qui
prend en paramètre un champignon au format chaîne de caractère, et retourne ce
champignon converti sous forme de liste.

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    l=chaine_champignon.split(',')
    return l
    
    

## Question 2 - compléter la fonction suivante pour charger le fichier csv
## contenant les champignons et retourne une liste de champignons
def charger_csv_champignons(nom_csv):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemppython3 knn_champignon.py tp_mushrooms_dataset_150.csvle(s) :
    $$$ 

    """
    l=[]
    with open(nom_csv,'r') as fichier:
        fichier.readline()
        for champi in fichier:
            l.append(charger_champignon(champi.rstrip()))
    return l

            
        
        

## Question 3 -- affiche quelques informations sur la liste
## de champignons donnée en paramètre
## - nombre de comestibles (e)
## - nombre de vénéneux (p)
## - nombre total de champignons
## (on considère que le statut comestible/vénéneux se situe sur le dernier attribut)
def affiche_stats_champignons(liste_champignons):
    cpt_e=0
    cpt_p=0
    for champignon in liste_champignons:
        if champignon[-1]== 'e':
            cpt_e+=1
        else:
            cpt_p+=1
    print('on a au total ',cpt_e +cpt_p,'champignons au total dont ',cpt_e,'champignons comestibles et ',cpt_p,'champignons veneneux')        

## Question 4 -- calcule la distance euclidienne entre un champignon et
##  un autre champignon
## retourne la distance euclidienne calculée
## (attention à ignorer la classe)
def distance_euclidienne(champignon1, champignon2):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    somme=0
    for i in range(0,len(champignon1)-1):
        if champignon1[i] == champignon2[i]:
            sous_somme=0
        else:
            sous_somme=1
        somme+=sous_somme    
    return math.sqrt(somme)

## Question 5 -- retourne le champignon de la liste le plus proche du champignon
## donné en paramètre (s'il y a plusieurs champignons à la même distance, on retourne le 1er rencontré)
def plus_proche_voisin(champignon, liste_champignons):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    plus_proche=liste_champignons[0]
    for champi in liste_champignons[1:]:
        if distance_euclidienne(champignon,champi)<distance_euclidienne(champignon,plus_proche):
            plus_proche=champi
    return plus_proche        
    

## Question 6 -- retourne le statut prédit du champignon donné en paramètre
## en utilisant k-nn avec k=1 sur la liste_champignon donnée en paramètre
def k1nn(champignon, liste_champignons):
    return plus_proche_voisin(champignon,liste_champignons)[-1]

####### Facultatif #######
## Question 7 -- retourne les k champignons de la liste les plus proches du champignon
## donné en paramètre (s'il y a plusieurs champignons à la même distance, on retourne les 1ers rencontrés jusqu'à atteindre K)
## vous pouvez réutiliser la fonction plus_proche_voisin en supprimant
## des éléments de la liste jusqu'à obtenir le nombre désiré
def plus_proche_voisins(champignon, liste_champignons, k):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ sorted([('az',125),('aze',201)('azert',145)],key=compare_champignon)
    

    """
    liste_dist=[]
    for champignons in liste_champignons:
        liste_dist.append((champignons,distance_euclidienne(champignon,champignons)))
    liste_trie=sorted(liste_dist,key=compare_champignon)[0:k]
    
    return [elm[0] for elm in liste_trie]
 
        
        

## Question 8 -- retourne le statut du champignon (p ou e) majoritaire dans
## la liste donnée en paramètre
def vote_majoritaire(liste_champignons):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    cpt_e=0
    cpt_p=0                

    for champignons in liste_champignons:
        if champignons[-1]=='e':
            cpt_e+=1
        else:
            cpt_p+=1
    if max(cpt_e,cpt_p)==cpt_e:
        return 'e'
    else:
        return 'p'
        
    

## Question 9 -- retourne le statut prédit du champignon donné en paramètre
## pour la valeur de k donnée en paramètre, à partir des voisins déterminés
## dans la liste_champignon
def knn(champignon, liste_champignons, k):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    plus_proche=plus_proche_voisins(champignon, liste_champignons, k)
    vote1 =vote_majoritaire(plus_proche)
    vote2=vote_pondere(plus_proche,champignon)
    if vote1==vote2:
        return vote1
    else:
        return f"statut partage entre les deux methodes a savoir le vote majoritaire et le vote pondere vote majoritaire renvoie {vote1} et vote pondere renvoie {vote2} libre choix a vous de decider tout ensachant que le vote pondere a fait ses preuves"
        
         
        
def compare_champignon(tuple1)->int:
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    
    return tuple1[1]

## Question 10) variante k-nn vote pondéré
def vote_pondere(liste_champignons,champignon):
    """à_remplacer_par_ce_que_fait_la_fonction

    Précondition : 
    Exemple(s) :
    $$$ 

    """
    cpt_e=0
    cpt_p=0                

    for champignons in liste_champignons:
        if champignons[0][-1]=='e':
            cpt_e+=1/distance_euclidienne(champignon,champignons)**2
        else:
            cpt_p+=1/distance_euclidienne(champignon,champignons)**2
    if max(cpt_e,cpt_p)==cpt_e:
        return 'p'
    else:
        return 'e'
        

#### Ne pas modifier sous cette ligne
def main():
    # arguments
    if(len(sys.argv) < 2):
        print("USAGE : python3 knn_champignon.py <fichier.csv>")
    else:
        p_nom_csv = sys.argv[1]
        print("Chargement du fichier " + p_nom_csv)
        champignons = charger_csv_champignons(p_nom_csv)
        print(f"fichier {p_nom_csv} chargé")
        affiche_stats_champignons(champignons)
        # menu
        k = int(input("Entrez une valeur de K"))
        ligne = " "
        while ligne:
            ligne = input("Entrez un individu à évaluer (valeurs séparées par des ',', comme dans le fichier chargé)")
            champignon = charger_champignon(ligne)
            if(k==1):
                print(f"Statut du champignon : {k1nn(champignon, champignons)}")
            else:
                print(f"Statut du champignon : {knn(champignon, champignons, k)}")

if __name__ == '__main__':
    main()
