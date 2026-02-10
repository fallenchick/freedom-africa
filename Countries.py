class Strongman:
    def __init__(self,name,strength):
        self.name=name
        self.strength=strength
class Country:
    def __init__(self,name,region,colony,elect_stab,coup_stab,is_battleground,adjacents,pos):
        self.name=name
        self.region=region
        self.colony=colony
        self.elect_stab=elect_stab
        self.coup_stab=coup_stab
        self.is_battleground=is_battleground
        self.adjacents=adjacents
        self.controller=None
        self.A_sp=0
        self.L_sp=0
        self.strongman=None
        self.democracy=0
        self.pos=pos #Top left pos on map
        self.highlight=0
Egypt=Country("Egypt","N","GB",6,4,1,["Libya","Sudan"],(3506,687))
Libya=Country("Libya","N","IT",6,4,1,["Egypt","Tunisia","Chad"],(2660,623))
Tunisia=Country("Tunisia","N","FR",5,5,0,["Algeria","Libya"],(2369,232))
Algeria=Country("Algeria","N","FR",6,5,1,["Morocco","Tunisia","Mali","Nigel"],(1798,249))
Morocco=Country("Morocco","N","FR",5,6,0,["Algeria","W.Sahara"],(1227,283))
W_Sahara=Country("W.Sahara","N","ES",6,6,0,["Morocco","Mauritania"],(840,595))
Mauritania=Country("Mauritania","W","FR",5,4,0,["W.Sahara","Mali","Senegal"],(902,1028))
Cabo_Verde=Country("Cabo Verde","W","PT",4,7,0,["Guinea Bissau"],(310,1261))
Gambia=Country("Gambia","W","GB",5,4,0,["Senegal"],(565,1532))
Senegal=Country("Senegal","W","FR",5,6,1,["Gambia","Mauritania","Guinea Bissau"],(948,1374))
Mali=Country("Mali","W","FR",5,3,0,["Mauritania","Algeria","Guinea","Bukina Faso","Nigel"],(1498,1294))
Niger=Country("Niger","W","FR",5,3,0,["Mali","Algeria","Nigeria","Bukina Faso","Chad"],(2281,1311))
Guinea_Bissau=Country("Guinea Bissau","W","PT",5,3,0,["Cabo Verde","Guinea","Senegal"],(357,1853))
Guinea=Country("Guinea","W","FR",6,4,0,["Guinea Bissau","Mali","Sierra Leone","Ivory Coast"],(844,1836))
Bukina_Faso=Country("Bukina Faso","W","FR",5,3,0,["Mali","Niger","Ivory Coast","Ghana"],(1495,1662))
Sierra_Leone=Country("Sierra Leone","W","GB",5,3,0,["Guinea","Liberia"],(357,2145))
Liberia=Country("Liberia","W",None,5,5,0,["Sierra Leone","Ivory Coast"],(702,2348))
Ivory_Coast=Country("Ivory Coast","W","FR",6,4,1,["Guinea","Bukina Faso","Liberia","Ghana"],(1073,2166))
Ghana=Country("Ghana","W","GB",5,4,1,["Ivory Coast","Bukina Faso","Togo"],(1477,2023))
Togo=Country("Togo","W","FR",5,4,0,["Ghana","Benin"],(1807,2244))
Benin=Country("Benin","W","GB",5,4,0,["Togo","Nigeria"],(2152,2065))
Nigeria=Country("Nigeria","W","GB",6,5,1,["Niger","Benin","Cameroon"],(2352,1753))
Chad=Country("Chad","C","FR",5,4,0,["Libya","Niger","Sudan","Cameroon","Cen.Africa"],(2869,1533))
Cameroon=Country("Cameroon","C","FR",6,6,1,["Nigeria","Chad","Eq.Guinea","Cen.Africa"],(2661,2138))
Cen_Africa=Country("Cen.Africa","C","FR",6,4,0,["Chad","Cameroon","S.Sudan","Congo Dem.Rep."],(3123,2117))
Eq_Guinea=Country("Eq.Guinea","C","ES",6,4,0,["Sao Tome and Principe","Cameroon"],(2357,2375))
Sao_Tome_and_Principe=Country("Sao Tome and Principe","C","PT",4,4,0,["Eq.Guinea","Gabon"],(1903,2629))
Gabon=Country("Gabon","C","FR",5,4,0,["Sao Tome and Principe","Congo"],(2361,2750))
Congo=Country("Congo","C","FR",6,4,0,["Gabon","Congo Dem.Rep."],(2803,2817))
Congo_Dem_Rep=Country("Congo Dem.Rep.","C","BE",6,4,1,["Cen.Africa","Congo","Uganda","Rwanda","Angola"],(3319,2692))
Sudan=Country("Sudan","E","GB",6,4,0,["Egypt","Chad","S.Sudan"],(3623,1463))
S_Sudan=Country("S.Sudan","E","GB",5,3,0,["Sudan","Cen.Africa","Ethiopia","Uganda"],(3631,2022))
Eritrea=Country("Eritrea","E","IT",6,6,0,["Ethiopia"],(4232,1708))
Djibouti=Country("Djibouti","E","FR",6,6,0,["Ethiopia"],(4652,1892))
Ethiopia=Country("Ethiopia","E",None,6,4,1,["S.Sudan","Eritrea","Djibouti","Somalia"],(4315,2188))
Somalia=Country("Somalia","E","IT",6,4,0,["Ethiopia","Kenya"],(5015,2167))
Kenya=Country("Kenya","E","GB",5,6,1,["Uganda","Kenya","Tanzania"],(4485,2596))
Tanzania=Country("Tanzania","E","GB",5,6,1,["Burundi","Malawi","Kenya"],(4306,3083))
Uganda=Country("Uganda","E","GB",6,4,0,["S.Sudan","Congo Dem.Rep.","Kenya","Rwanda"],(3890,2433))
Rwanda=Country("Rwanda","E","BE",6,4,0,["Uganda","Congo Dem.Rep.","Burundi"],(3785,2775))
Burundi=Country("Burundi","E","BE",5,3,0,["Rwanda","Tanzania"],(3756,3125))
Angola=Country("Angola","S","PT",6,5,1,["Congo Dem.Rep.","Zambia","Namibia"],(2709,3452))
Zambia=Country("Zambia","S","GB",5,5,1,["Angola","Malawi","Zimbabwe"],(3313,3602))
Malawi=Country("Malawi","S","GB",5,6,0,["Zambia","Tanzania","Mozambique"],(3905,3598))
Namibia=Country("Namibia","S","GB",4,6,0,["Angola","Botswana","S.Africa"],(2659,4052))
Botswana=Country("Botswana","S","GB",4,7,0,["Namibia","Zimbabwe"],(3155,4098))
Zimbabwe=Country("Zimbabwe","S","GB",6,4,0,["Zambia","Botswana","Mozambique","S.Africa"],(3596,3923))
Mozambique=Country("Mozambique","S","PT",5,5,0,["Zimbabwe","Malawi","S.Africa","Madagascar"],(4034,4077))
S_Africa=Country("S.Africa","S","GB",4,7,1,["Namibia","Zimbabwe","Mozambique","Swaziland","Lesotho"],(3055,4514))
Swaziland=Country("Swaziland","S","GB",5,5,0,["S.Africa"],(3834,4534))
Lesotho=Country("Lesotho","S","GB",5,4,0,["S.Africa"],(3405,4802))
Madagascar=Country("Madagascar","S","FR",5,4,0,["Mozambique","Comoros","Mauritius","Seychelles"],(4659,4044))
Comoros=Country("Comoros","S","FR",5,3,0,["Madagascar"],(4525,3553))
Seychelles=Country("Seychelles","S","GB",4,5,0,["Madagascar"],(4987,3343))
Mauritius=Country("Mauritius","S","GB",4,7,0,["Madagascar"],(4984,4364))

countryList=[Egypt,Libya,Tunisia,Algeria,Morocco,W_Sahara,
             Mauritania,Cabo_Verde,Gambia,Senegal,Mali,Niger,Guinea_Bissau,Guinea,
             Bukina_Faso,Sierra_Leone,Liberia,Ivory_Coast,Ghana,Togo,Benin,Nigeria,
             Chad,Cameroon,Cen_Africa,Eq_Guinea,Sao_Tome_and_Principe,Gabon,Congo,Congo_Dem_Rep,
             Sudan,S_Sudan,Eritrea,Djibouti,Ethiopia,Somalia,
             Kenya,Tanzania,Uganda,Rwanda,Burundi,
             Angola,Zambia,Malawi,Namibia,Botswana,Zimbabwe,Mozambique,
             S_Africa,Swaziland,Lesotho,Madagascar,Comoros,Seychelles,Mauritius]
country_dict={}
for c in countryList:
    country_dict[c.name]=c
def setup():
    Egypt.A_sp=2
    Egypt.L_sp=1
    Egypt.controller="A"
    Ethiopia.A_sp=2
    Ethiopia.L_sp=1
    Ethiopia.controller="A"
    Ethiopia.strongman=Strongman("Selassie",3)
    S_Africa.A_sp=2
    S_Africa.L_sp=2
    S_Africa.controller="A"
    Liberia.A_sp=1
    Liberia.L_sp=1
    Liberia.democracy=1
    Liberia.controller="A"
setup()
def calc_can_place_influence(player):#player="A"or"L",use right before place
    can_place=set()
    if player=="A":
        for c in countryList:
            if c.A_sp>0:
                can_place.add(c)
                for cname in c.adjacents:
                    can_place.add(country_dict[cname])
            if c.strongman!=None:
                can_place.add(c)
    if player=="L":
        for c in countryList:
            if c.L_sp>0:
                can_place.add(c)
                for cname in c.adjacents:
                    can_place.add(country_dict[cname])
            if c.democracy>0:
                can_place.add(c)
    return list(can_place)
def calc_adjacent_modifier(c,player):
    A_control=0
    L_control=0
    for c2 in c.adjacents:
        if country_dict[c2].controller=="A":
            A_control+=1
        elif country_dict[c2].controller=="L":
            L_control+=1
    if player=="A" and A_control>L_control:
        return 1
    if player=="L" and L_control>A_control:
        return 1
    return 0
def calc_elect_need_roll(c,player,drm_player,drm_event=0):
    A_value=c.A_sp
    if c.strongman!=None:
        A_value+=c.strongman.strength
    L_value=c.L_sp+c.democracy
    adj=calc_adjacent_modifier(c,player)
    if player=="A":
        #A_value-L_value+drm_player+drm_event+adjacent_modifier+dice>=elect_stab
        return c.elect_stab-(A_value-L_value+drm_player+drm_event+adj)
    if player=="L":
        #A_value-L_value+drm_player+drm_event+dice>=c 
        return c.elect_stab-(L_value-A_value+drm_player+drm_event+adj)
def calc_coup_need_roll(c,op,player,drm_player,drm_event=0):
    threshold=0
    adj=calc_adjacent_modifier(c,player)
    if c.strongman!=None:
        threshold=c.strongman.strength-1
    #op+drm_player+drm_event+adj-c.coup_stab-c.democracy+dice>threshold >=threshold+1
    return c.coup_stab+c.democracy+threshold+1-(op+drm_player+drm_event+adj)

# 按殖民地分类的国家列表
GB = [c for c in countryList if c.colony == "GB"]  # 英国殖民地

