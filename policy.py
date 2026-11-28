# Cynthia's Gauntlet battle policy. Uses only own party, the visible opponent and legal_actions.
# It never reads battle_history.
# Stat, move and type tables come from PokeAPI-based data (BSD-3-Clause,
# Copyright (c) 2013-2023 Paul Hallett and PokeAPI contributors).
BASE={"bulbasaur":(45,49,49,65,65,45),"ivysaur":(60,62,63,80,80,60),"venusaur":(80,82,83,100,100,80),"charmander":(39,52,43,60,50,65),"charmeleon":(58,64,58,80,65,80),"charizard":(78,84,78,109,85,100),"squirtle":(44,48,65,50,64,43),"wartortle":(59,63,80,65,80,58),"blastoise":(79,83,100,85,105,78),"caterpie":(45,30,35,20,20,45),"metapod":(50,20,55,25,25,30),"butterfree":(60,45,50,80,80,70),"weedle":(40,35,30,20,20,50),"kakuna":(45,25,50,25,25,35),"beedrill":(65,80,40,45,80,75),"pidgey":(40,45,40,35,35,56),"pidgeotto":(63,60,55,50,50,71),"pidgeot":(83,80,75,70,70,91),"rattata":(30,56,35,25,35,72),"raticate":(55,81,60,50,70,97),"spearow":(40,60,30,31,31,70),"fearow":(65,90,65,61,61,100),"ekans":(35,60,44,40,54,55),"arbok":(60,85,69,65,79,80),"pichu":(20,40,15,35,35,60),"pikachu":(35,55,30,50,40,90),"raichu":(60,90,55,90,80,100),"sandshrew":(50,75,85,20,30,40),"sandslash":(75,100,110,45,55,65),"nidoran-f":(55,47,52,40,40,41),"nidorina":(70,62,67,55,55,56),"nidoqueen":(90,82,87,75,85,76),"nidoran-m":(46,57,40,40,40,50),"nidorino":(61,72,57,55,55,65),"nidoking":(81,92,77,85,75,85),"cleffa":(50,25,28,45,55,15),"clefairy":(70,45,48,60,65,35),"clefable":(95,70,73,85,90,60),"vulpix":(38,41,40,50,65,65),"ninetales":(73,76,75,81,100,100),"igglybuff":(90,30,15,40,20,15),"jigglypuff":(115,45,20,45,25,20),"wigglytuff":(140,70,45,75,50,45),"zubat":(40,45,35,30,40,55),"golbat":(75,80,70,65,75,90),"crobat":(85,90,80,70,80,130),"oddish":(45,50,55,75,65,30),"gloom":(60,65,70,85,75,40),"vileplume":(75,80,85,100,90,50),"bellossom":(75,80,85,90,100,50),"paras":(35,70,55,45,55,25),"parasect":(60,95,80,60,80,30),"venonat":(60,55,50,40,55,45),"venomoth":(70,65,60,90,75,90),"diglett":(10,55,25,35,45,95),"dugtrio":(35,80,50,50,70,120),"meowth":(40,45,35,40,40,90),"persian":(65,70,60,65,65,115),"psyduck":(50,52,48,65,50,55),"golduck":(80,82,78,95,80,85),"mankey":(40,80,35,35,45,70),"primeape":(65,105,60,60,70,95),"growlithe":(55,70,45,70,50,60),"arcanine":(90,110,80,100,80,95),"poliwag":(40,50,40,40,40,90),"poliwhirl":(65,65,65,50,50,90),"poliwrath":(90,85,95,70,90,70),"politoed":(90,75,75,90,100,70),"abra":(25,20,15,105,55,90),"kadabra":(40,35,30,120,70,105),"alakazam":(55,50,45,135,85,120),"machop":(70,80,50,35,35,35),"machoke":(80,100,70,50,60,45),"machamp":(90,130,80,65,85,55),"bellsprout":(50,75,35,70,30,40),"weepinbell":(65,90,50,85,45,55),"victreebel":(80,105,65,100,60,70),"tentacool":(40,40,35,50,100,70),"tentacruel":(80,70,65,80,120,100),"geodude":(40,80,100,30,30,20),"graveler":(55,95,115,45,45,35),"golem":(80,110,130,55,65,45),"ponyta":(50,85,55,65,65,90),"rapidash":(65,100,70,80,80,105),"slowpoke":(90,65,65,40,40,15),"slowbro":(95,75,110,100,80,30),"slowking":(95,75,80,100,110,30),"magnemite":(25,35,70,95,55,45),"magneton":(50,60,95,120,70,70),"magnezone":(70,70,115,130,90,60),"farfetchd":(52,65,55,58,62,60),"doduo":(35,85,45,35,35,75),"dodrio":(60,110,70,60,60,100),"seel":(65,45,55,45,70,45),"dewgong":(90,70,80,70,95,70),"grimer":(80,80,50,40,50,25),"muk":(105,105,75,65,100,50),"shellder":(30,65,100,45,25,40),"cloyster":(50,95,180,85,45,70),"gastly":(30,35,30,100,35,80),"haunter":(45,50,45,115,55,95),"gengar":(60,65,60,130,75,110),"onix":(35,45,160,30,45,70),"steelix":(75,85,200,55,65,30),"drowzee":(60,48,45,43,90,42),"hypno":(85,73,70,73,115,67),"krabby":(30,105,90,25,25,50),"kingler":(55,130,115,50,50,75),"voltorb":(40,30,50,55,55,100),"electrode":(60,50,70,80,80,140),"exeggcute":(60,40,80,60,45,40),"exeggutor":(95,95,85,125,65,55),"cubone":(50,50,95,40,50,35),"marowak":(60,80,110,50,80,45),"tyrogue":(35,35,35,35,35,35),"hitmonlee":(50,120,53,35,110,87),"hitmonchan":(50,105,79,35,110,76),"hitmontop":(50,95,95,35,110,70),"lickitung":(90,55,75,60,75,30),"lickilicky":(110,85,95,80,95,50),"koffing":(40,65,95,60,45,35),"weezing":(65,90,120,85,70,60),"rhyhorn":(80,85,95,30,30,25),"rhydon":(105,130,120,45,45,40),"rhyperior":(115,140,130,55,55,40),"happiny":(100,5,5,15,65,30),"chansey":(250,5,5,35,105,50),"blissey":(255,10,10,75,135,55),"tangela":(65,55,115,100,40,60),"tangrowth":(100,100,125,110,50,50),"kangaskhan":(105,95,80,40,80,90),"horsea":(30,40,70,70,25,60),"seadra":(55,65,95,95,45,85),"kingdra":(75,95,95,95,95,85),"goldeen":(45,67,60,35,50,63),"seaking":(80,92,65,65,80,68),"staryu":(30,45,55,70,55,85),"starmie":(60,75,85,100,85,115),"mime-jr":(20,25,45,70,90,60),"mr-mime":(40,45,65,100,120,90),"scyther":(70,110,80,55,80,105),"scizor":(70,130,100,55,80,65),"smoochum":(45,30,15,85,65,65),"jynx":(65,50,35,115,95,95),"elekid":(45,63,37,65,55,95),"electabuzz":(65,83,57,95,85,105),"electivire":(75,123,67,95,85,95),"magby":(45,75,37,70,55,83),"magmar":(65,95,57,100,85,93),"magmortar":(75,95,67,125,95,83),"pinsir":(65,125,100,55,70,85),"tauros":(75,100,95,40,70,110),"magikarp":(20,10,55,15,20,80),"gyarados":(95,125,79,60,100,81),"lapras":(130,85,80,85,95,60),"ditto":(48,48,48,48,48,48),"eevee":(55,55,50,45,65,55),"vaporeon":(130,65,60,110,95,65),"jolteon":(65,65,60,110,95,130),"flareon":(65,130,60,95,110,65),"espeon":(65,65,60,130,95,110),"umbreon":(95,65,110,60,130,65),"leafeon":(65,110,130,60,65,95),"glaceon":(65,60,110,130,95,65),"porygon":(65,60,70,85,75,40),"porygon2":(85,80,90,105,95,60),"porygon-z":(85,80,70,135,75,90),"omanyte":(35,40,100,90,55,35),"omastar":(70,60,125,115,70,55),"kabuto":(30,80,90,55,45,55),"kabutops":(60,115,105,65,70,80),"aerodactyl":(80,105,65,60,75,130),"munchlax":(135,85,40,40,85,5),"snorlax":(160,110,65,65,110,30),"articuno":(90,85,100,95,125,85),"zapdos":(90,90,85,125,90,100),"moltres":(90,100,90,125,85,90),"dratini":(41,64,45,50,50,50),"dragonair":(61,84,65,70,70,70),"dragonite":(91,134,95,100,100,80),"mewtwo":(106,110,90,154,90,130),"mew":(100,100,100,100,100,100),"chikorita":(45,49,65,49,65,45),"bayleef":(60,62,80,63,80,60),"meganium":(80,82,100,83,100,80),"cyndaquil":(39,52,43,60,50,65),"quilava":(58,64,58,80,65,80),"typhlosion":(78,84,78,109,85,100),"totodile":(50,65,64,44,48,43),"croconaw":(65,80,80,59,63,58),"feraligatr":(85,105,100,79,83,78),"sentret":(35,46,34,35,45,20),"furret":(85,76,64,45,55,90),"hoothoot":(60,30,30,36,56,50),"noctowl":(100,50,50,76,96,70),"ledyba":(40,20,30,40,80,55),"ledian":(55,35,50,55,110,85),"spinarak":(40,60,40,40,40,30),"ariados":(70,90,70,60,60,40),"chinchou":(75,38,38,56,56,67),"lanturn":(125,58,58,76,76,67),"togepi":(35,20,65,40,65,20),"togetic":(55,40,85,80,105,40),"togekiss":(85,50,95,120,115,80),"natu":(40,50,45,70,45,70),"xatu":(65,75,70,95,70,95),"mareep":(55,40,40,65,45,35),"flaaffy":(70,55,55,80,60,45),"ampharos":(90,75,75,115,90,55),"azurill":(50,20,40,20,40,20),"marill":(70,20,50,20,50,40),"azumarill":(100,50,80,50,80,50),"bonsly":(50,80,95,10,45,10),"sudowoodo":(70,100,115,30,65,30),"hoppip":(35,35,40,35,55,50),"skiploom":(55,45,50,45,65,80),"jumpluff":(75,55,70,55,85,110),"aipom":(55,70,55,40,55,85),"ambipom":(75,100,66,60,66,115),"sunkern":(30,30,30,30,30,30),"sunflora":(75,75,55,105,85,30),"yanma":(65,65,45,75,45,95),"yanmega":(86,76,86,116,56,95),"wooper":(55,45,45,25,25,15),"quagsire":(95,85,85,65,65,35),"murkrow":(60,85,42,85,42,91),"honchkrow":(100,125,52,105,52,71),"misdreavus":(60,60,60,85,85,85),"mismagius":(60,60,60,105,105,105),"unown":(48,72,48,72,48,48),"wynaut":(95,23,48,23,48,23),"wobbuffet":(190,33,58,33,58,33),"girafarig":(70,80,65,90,65,85),"pineco":(50,65,90,35,35,15),"forretress":(75,90,140,60,60,40),"dunsparce":(100,70,70,65,65,45),"gligar":(65,75,105,35,65,85),"gliscor":(75,95,125,45,75,95),"snubbull":(60,80,50,40,40,30),"granbull":(90,120,75,60,60,45),"qwilfish":(65,95,75,55,55,85),"shuckle":(20,10,230,10,230,5),"heracross":(80,125,75,40,95,85),"sneasel":(55,95,55,35,75,115),"weavile":(70,120,65,45,85,125),"teddiursa":(60,80,50,50,50,40),"ursaring":(90,130,75,75,75,55),"slugma":(40,40,40,70,40,20),"magcargo":(50,50,120,80,80,30),"swinub":(50,50,40,30,30,50),"piloswine":(100,100,80,60,60,50),"mamoswine":(110,130,80,70,60,80),"corsola":(55,55,85,65,85,35),"remoraid":(35,65,35,65,35,65),"octillery":(75,105,75,105,75,45),"delibird":(45,55,45,65,45,75),"mantyke":(45,20,50,60,120,50),"mantine":(65,40,70,80,140,70),"skarmory":(65,80,140,40,70,70),"houndour":(45,60,30,80,50,65),"houndoom":(75,90,50,110,80,95),"phanpy":(90,60,60,40,40,40),"donphan":(90,120,120,60,60,50),"stantler":(73,95,62,85,65,85),"smeargle":(55,20,35,20,45,75),"miltank":(95,80,105,40,70,100),"raikou":(90,85,75,115,100,115),"entei":(115,115,85,90,75,100),"suicune":(100,75,115,90,115,85),"larvitar":(50,64,50,45,50,41),"pupitar":(70,84,70,65,70,51),"tyranitar":(100,134,110,95,100,61),"lugia":(106,90,130,90,154,110),"ho-oh":(106,130,90,110,154,90),"celebi":(100,100,100,100,100,100),"treecko":(40,45,35,65,55,70),"grovyle":(50,65,45,85,65,95),"sceptile":(70,85,65,105,85,120),"torchic":(45,60,40,70,50,45),"combusken":(60,85,60,85,60,55),"blaziken":(80,120,70,110,70,80),"mudkip":(50,70,50,50,50,40),"marshtomp":(70,85,70,60,70,50),"swampert":(100,110,90,85,90,60),"poochyena":(35,55,35,30,30,35),"mightyena":(70,90,70,60,60,70),"zigzagoon":(38,30,41,30,41,60),"linoone":(78,70,61,50,61,100),"wurmple":(45,45,35,20,30,20),"silcoon":(50,35,55,25,25,15),"beautifly":(60,70,50,90,50,65),"cascoon":(50,35,55,25,25,15),"dustox":(60,50,70,50,90,65),"lotad":(40,30,30,40,50,30),"lombre":(60,50,50,60,70,50),"ludicolo":(80,70,70,90,100,70),"seedot":(40,40,50,30,30,30),"nuzleaf":(70,70,40,60,40,60),"shiftry":(90,100,60,90,60,80),"taillow":(40,55,30,30,30,85),"swellow":(60,85,60,50,50,125),"wingull":(40,30,30,55,30,85),"pelipper":(60,50,100,85,70,65),"ralts":(28,25,25,45,35,40),"kirlia":(38,35,35,65,55,50),"gardevoir":(68,65,65,125,115,80),"gallade":(68,125,65,65,115,80),"surskit":(40,30,32,50,52,65),"masquerain":(70,60,62,80,82,60),"shroomish":(60,40,60,40,60,35),"breloom":(60,130,80,60,60,70),"slakoth":(60,60,60,35,35,30),"vigoroth":(80,80,80,55,55,90),"slaking":(150,160,100,95,65,100),"nincada":(31,45,90,30,30,40),"ninjask":(61,90,45,50,50,160),"shedinja":(1,90,45,30,30,40),"whismur":(64,51,23,51,23,28),"loudred":(84,71,43,71,43,48),"exploud":(104,91,63,91,63,68),"makuhita":(72,60,30,20,30,25),"hariyama":(144,120,60,40,60,50),"nosepass":(30,45,135,45,90,30),"probopass":(60,55,145,75,150,40),"skitty":(50,45,45,35,35,50),"delcatty":(70,65,65,55,55,70),"sableye":(50,75,75,65,65,50),"mawile":(50,85,85,55,55,50),"aron":(50,70,100,40,40,30),"lairon":(60,90,140,50,50,40),"aggron":(70,110,180,60,60,50),"meditite":(30,40,55,40,55,60),"medicham":(60,60,75,60,75,80),"electrike":(40,45,40,65,40,65),"manectric":(70,75,60,105,60,105),"plusle":(60,50,40,85,75,95),"minun":(60,40,50,75,85,95),"volbeat":(65,73,55,47,75,85),"illumise":(65,47,55,73,75,85),"budew":(40,30,35,50,70,55),"roselia":(50,60,45,100,80,65),"roserade":(60,70,55,125,105,90),"gulpin":(70,43,53,43,53,40),"swalot":(100,73,83,73,83,55),"carvanha":(45,90,20,65,20,65),"sharpedo":(70,120,40,95,40,95),"wailmer":(130,70,35,70,35,60),"wailord":(170,90,45,90,45,60),"numel":(60,60,40,65,45,35),"camerupt":(70,100,70,105,75,40),"torkoal":(70,85,140,85,70,20),"spoink":(60,25,35,70,80,60),"grumpig":(80,45,65,90,110,80),"spinda":(60,60,60,60,60,60),"trapinch":(45,100,45,45,45,10),"vibrava":(50,70,50,50,50,70),"flygon":(80,100,80,80,80,100),"cacnea":(50,85,40,85,40,35),"cacturne":(70,115,60,115,60,55),"swablu":(45,40,60,40,75,50),"altaria":(75,70,90,70,105,80),"zangoose":(73,115,60,60,60,90),"seviper":(73,100,60,100,60,65),"lunatone":(70,55,65,95,85,70),"solrock":(70,95,85,55,65,70),"barboach":(50,48,43,46,41,60),"whiscash":(110,78,73,76,71,60),"corphish":(43,80,65,50,35,35),"crawdaunt":(63,120,85,90,55,55),"baltoy":(40,40,55,40,70,55),"claydol":(60,70,105,70,120,75),"lileep":(66,41,77,61,87,23),"cradily":(86,81,97,81,107,43),"anorith":(45,95,50,40,50,75),"armaldo":(75,125,100,70,80,45),"feebas":(20,15,20,10,55,80),"milotic":(95,60,79,100,125,81),"castform":(70,70,70,70,70,70),"kecleon":(60,90,70,60,120,40),"shuppet":(44,75,35,63,33,45),"banette":(64,115,65,83,63,65),"duskull":(20,40,90,30,90,25),"dusclops":(40,70,130,60,130,25),"dusknoir":(45,100,135,65,135,45),"tropius":(99,68,83,72,87,51),"chingling":(45,30,50,65,50,45),"chimecho":(65,50,70,95,80,65),"absol":(65,130,60,75,60,75),"snorunt":(50,50,50,50,50,50),"glalie":(80,80,80,80,80,80),"froslass":(70,80,70,80,70,110),"spheal":(70,40,50,55,50,25),"sealeo":(90,60,70,75,70,45),"walrein":(110,80,90,95,90,65),"clamperl":(35,64,85,74,55,32),"huntail":(55,104,105,94,75,52),"gorebyss":(55,84,105,114,75,52),"relicanth":(100,90,130,45,65,55),"luvdisc":(43,30,55,40,65,97),"bagon":(45,75,60,40,30,50),"shelgon":(65,95,100,60,50,50),"salamence":(95,135,80,110,80,100),"beldum":(40,55,80,35,60,30),"metang":(60,75,100,55,80,50),"metagross":(80,135,130,95,90,70),"regirock":(80,100,200,50,100,50),"regice":(80,50,100,100,200,50),"registeel":(80,75,150,75,150,50),"latias":(80,80,90,110,130,110),"latios":(80,90,80,130,110,110),"kyogre":(100,100,90,150,140,90),"groudon":(100,150,140,100,90,90),"rayquaza":(105,150,90,150,90,95),"jirachi":(100,100,100,100,100,100),"deoxys-normal":(50,150,50,150,50,150),"turtwig":(55,68,64,45,55,31),"grotle":(75,89,85,55,65,36),"torterra":(95,109,105,75,85,56),"chimchar":(44,58,44,58,44,61),"monferno":(64,78,52,78,52,81),"infernape":(76,104,71,104,71,108),"piplup":(53,51,53,61,56,40),"prinplup":(64,66,68,81,76,50),"empoleon":(84,86,88,111,101,60),"starly":(40,55,30,30,30,60),"staravia":(55,75,50,40,40,80),"staraptor":(85,120,70,50,50,100),"bidoof":(59,45,40,35,40,31),"bibarel":(79,85,60,55,60,71),"kricketot":(37,25,41,25,41,25),"kricketune":(77,85,51,55,51,65),"shinx":(45,65,34,40,34,45),"luxio":(60,85,49,60,49,60),"luxray":(80,120,79,95,79,70),"cranidos":(67,125,40,30,30,58),"rampardos":(97,165,60,65,50,58),"shieldon":(30,42,118,42,88,30),"bastiodon":(60,52,168,47,138,30),"burmy":(40,29,45,29,45,36),"wormadam-plant":(60,59,85,79,105,36),"mothim":(70,94,50,94,50,66),"combee":(30,30,42,30,42,70),"vespiquen":(70,80,102,80,102,40),"pachirisu":(60,45,70,45,90,95),"buizel":(55,65,35,60,30,85),"floatzel":(85,105,55,85,50,115),"cherubi":(45,35,45,62,53,35),"cherrim":(70,60,70,87,78,85),"shellos":(76,48,48,57,62,34),"gastrodon":(111,83,68,92,82,39),"drifloon":(90,50,34,60,44,70),"drifblim":(150,80,44,90,54,80),"buneary":(55,66,44,44,56,85),"lopunny":(65,76,84,54,96,105),"glameow":(49,55,42,42,37,85),"purugly":(71,82,64,64,59,112),"stunky":(63,63,47,41,41,74),"skuntank":(103,93,67,71,61,84),"bronzor":(57,24,86,24,86,23),"bronzong":(67,89,116,79,116,33),"chatot":(76,65,45,92,42,91),"spiritomb":(50,92,108,92,108,35),"gible":(58,70,45,40,45,42),"gabite":(68,90,65,50,55,82),"garchomp":(108,130,95,80,85,102),"riolu":(40,70,40,35,40,60),"lucario":(70,110,70,115,70,90),"hippopotas":(68,72,78,38,42,32),"hippowdon":(108,112,118,68,72,47),"skorupi":(40,50,90,30,55,65),"drapion":(70,90,110,60,75,95),"croagunk":(48,61,40,61,40,50),"toxicroak":(83,106,65,86,65,85),"carnivine":(74,100,72,90,72,46),"finneon":(49,49,56,49,61,66),"lumineon":(69,69,76,69,86,91),"snover":(60,62,50,62,60,40),"abomasnow":(90,92,75,92,85,60),"rotom":(50,50,77,95,77,91),"uxie":(75,75,130,75,130,95),"mesprit":(80,105,105,105,105,80),"azelf":(75,125,70,125,70,115),"dialga":(100,120,120,150,100,90),"palkia":(90,120,100,150,120,100),"heatran":(91,90,106,130,106,77),"regigigas":(110,160,110,80,110,100),"giratina-altered":(150,100,120,100,120,90),"cresselia":(120,70,120,75,130,85),"phione":(80,80,80,80,80,80),"manaphy":(100,100,100,100,100,100),"darkrai":(70,90,90,135,90,125),"shaymin-land":(100,100,100,100,100,100),"arceus":(120,120,120,120,120,120)}
CHART={"bug":{"dark":2,"fighting":0.5,"fire":0.5,"flying":0.5,"ghost":0.5,"grass":2,"poison":0.5,"psychic":2,"steel":0.5},"dark":{"dark":0.5,"fighting":0.5,"ghost":2,"psychic":2,"steel":0.5},"dragon":{"dragon":2,"steel":0.5},"electric":{"dragon":0.5,"electric":0.5,"flying":2,"grass":0.5,"ground":0,"water":2},"fighting":{"bug":0.5,"dark":2,"flying":0.5,"ghost":0,"ice":2,"normal":2,"poison":0.5,"psychic":0.5,"rock":2,"steel":2},"fire":{"bug":2,"dragon":0.5,"fire":0.5,"grass":2,"ice":2,"rock":0.5,"steel":2,"water":0.5},"flying":{"bug":2,"electric":0.5,"fighting":2,"grass":2,"rock":0.5,"steel":0.5},"ghost":{"dark":0.5,"ghost":2,"normal":0,"psychic":2,"steel":0.5},"grass":{"bug":0.5,"dragon":0.5,"fire":0.5,"flying":0.5,"grass":0.5,"ground":2,"poison":0.5,"rock":2,"steel":0.5,"water":2},"ground":{"bug":0.5,"electric":2,"fire":2,"flying":0,"grass":0.5,"poison":2,"rock":2,"steel":2},"ice":{"dragon":2,"fire":0.5,"flying":2,"grass":2,"ground":2,"ice":0.5,"steel":0.5,"water":0.5},"normal":{"ghost":0,"rock":0.5,"steel":0.5},"poison":{"ghost":0.5,"grass":2,"ground":0.5,"poison":0.5,"rock":0.5,"steel":0},"psychic":{"dark":0,"fighting":2,"poison":2,"psychic":0.5,"steel":0.5},"rock":{"bug":2,"fighting":0.5,"fire":2,"flying":2,"ground":0.5,"ice":2,"steel":0.5},"steel":{"electric":0.5,"fire":0.5,"ice":2,"rock":2,"steel":0.5,"water":0.5},"water":{"dragon":0.5,"fire":2,"grass":0.5,"ground":2,"rock":2,"water":0.5}}
MOVES={"pound":("normal",40,True),"karate-chop":("fighting",50,True),"double-slap":("normal",15,True),"comet-punch":("normal",18,True),"mega-punch":("normal",80,True),"pay-day":("normal",40,True),"fire-punch":("fire",75,True),"ice-punch":("ice",75,True),"thunder-punch":("electric",75,True),"scratch":("normal",40,True),"vice-grip":("normal",55,True),"guillotine":("normal",80,True),"cut":("normal",50,True),"gust":("flying",40,False),"wing-attack":("flying",60,True),"slam":("normal",80,True),"vine-whip":("grass",35,True),"stomp":("normal",65,True),"double-kick":("fighting",30,True),"mega-kick":("normal",120,True),"rolling-kick":("fighting",60,True),"headbutt":("normal",70,True),"horn-attack":("normal",65,True),"fury-attack":("normal",15,True),"horn-drill":("normal",80,True),"tackle":("normal",35,True),"body-slam":("normal",85,True),"take-down":("normal",90,True),"double-edge":("normal",120,True),"poison-sting":("poison",15,True),"twineedle":("bug",25,True),"pin-missile":("bug",14,True),"bite":("dark",60,True),"sonic-boom":("normal",20,False),"acid":("poison",40,False),"ember":("fire",40,False),"flamethrower":("fire",95,False),"water-gun":("water",40,False),"hydro-pump":("water",120,False),"surf":("water",95,False),"ice-beam":("ice",95,False),"blizzard":("ice",120,False),"psybeam":("psychic",65,False),"bubble-beam":("water",65,False),"aurora-beam":("ice",65,False),"peck":("flying",35,True),"drill-peck":("flying",80,True),"submission":("fighting",80,True),"seismic-toss":("fighting",50,True),"strength":("normal",80,True),"absorb":("grass",20,False),"mega-drain":("grass",40,False),"razor-leaf":("grass",55,True),"dragon-rage":("dragon",40,False),"thunder-shock":("electric",40,False),"thunderbolt":("electric",95,False),"thunder":("electric",120,False),"rock-throw":("rock",50,True),"earthquake":("ground",100,True),"fissure":("ground",80,True),"confusion":("psychic",50,False),"psychic":("psychic",90,False),"quick-attack":("normal",40,True),"rage":("normal",20,True),"night-shade":("ghost",50,False),"egg-bomb":("normal",100,True),"lick":("ghost",20,True),"smog":("poison",20,False),"sludge":("poison",65,False),"bone-club":("ground",65,True),"fire-blast":("fire",120,False),"waterfall":("water",80,True),"swift":("normal",60,False),"spike-cannon":("normal",20,True),"constrict":("normal",10,True),"barrage":("normal",15,True),"leech-life":("bug",20,True),"bubble":("water",20,False),"dizzy-punch":("normal",70,True),"crabhammer":("water",90,True),"fury-swipes":("normal",18,True),"bonemerang":("ground",50,True),"rock-slide":("rock",75,True),"hyper-fang":("normal",80,True),"tri-attack":("normal",80,False),"slash":("normal",70,True),"flame-wheel":("fire",60,True),"aeroblast":("flying",100,False),"powder-snow":("ice",40,False),"mach-punch":("fighting",40,True),"feint-attack":("dark",60,True),"sludge-bomb":("poison",90,False),"octazooka":("water",65,False),"zap-cannon":("electric",120,False),"bone-rush":("ground",25,True),"giga-drain":("grass",60,False),"spark":("electric",65,True),"steel-wing":("steel",70,True),"sacred-fire":("fire",100,True),"dynamic-punch":("fighting",100,True),"megahorn":("bug",120,True),"dragon-breath":("dragon",60,False),"rapid-spin":("normal",20,True),"iron-tail":("steel",100,True),"metal-claw":("steel",50,True),"cross-chop":("fighting",100,True),"twister":("dragon",40,False),"crunch":("dark",80,True),"extreme-speed":("normal",80,True),"ancient-power":("rock",60,False),"shadow-ball":("ghost",80,False),"rock-smash":("fighting",40,True),"heat-wave":("fire",100,False),"brick-break":("fighting",75,True),"secret-power":("normal",70,True),"arm-thrust":("fighting",15,True),"luster-purge":("psychic",95,False),"mist-ball":("psychic",70,False),"blaze-kick":("fire",85,True),"needle-arm":("grass",60,True),"hyper-voice":("normal",90,False),"poison-fang":("poison",50,True),"crush-claw":("normal",75,True),"meteor-mash":("steel",100,True),"astonish":("ghost",30,True),"air-cutter":("flying",55,False),"silver-wind":("bug",60,False),"signal-beam":("bug",75,False),"shadow-punch":("ghost",60,True),"extrasensory":("psychic",80,False),"sky-uppercut":("fighting",85,True),"sheer-cold":("ice",80,False),"muddy-water":("water",95,False),"bullet-seed":("grass",10,True),"aerial-ace":("flying",60,True),"icicle-spear":("ice",10,True),"dragon-claw":("dragon",80,True),"poison-tail":("poison",50,True),"volt-tackle":("electric",120,True),"magical-leaf":("grass",60,False),"leaf-blade":("grass",90,True),"rock-blast":("rock",25,True),"shock-wave":("electric",60,False),"water-pulse":("water",60,False),"feint":("normal",50,True),"pluck":("flying",60,True),"u-turn":("bug",70,True),"close-combat":("fighting",120,True),"punishment":("dark",60,True),"flare-blitz":("fire",120,True),"force-palm":("fighting",60,True),"aura-sphere":("fighting",90,False),"poison-jab":("poison",80,True),"dark-pulse":("dark",80,False),"night-slash":("dark",70,True),"aqua-tail":("water",90,True),"seed-bomb":("grass",80,True),"air-slash":("flying",75,False),"x-scissor":("bug",80,True),"bug-buzz":("bug",90,False),"dragon-pulse":("dragon",90,False),"dragon-rush":("dragon",100,True),"power-gem":("rock",70,False),"drain-punch":("fighting",60,True),"vacuum-wave":("fighting",40,False),"focus-blast":("fighting",120,False),"energy-ball":("grass",80,False),"brave-bird":("flying",120,True),"earth-power":("ground",90,False),"bullet-punch":("steel",40,True),"ice-shard":("ice",40,True),"shadow-claw":("ghost",70,True),"thunder-fang":("electric",65,True),"ice-fang":("ice",65,True),"fire-fang":("fire",65,True),"shadow-sneak":("ghost",40,True),"mud-bomb":("ground",65,False),"psycho-cut":("psychic",70,True),"zen-headbutt":("psychic",80,True),"mirror-shot":("steel",65,False),"flash-cannon":("steel",80,False),"rock-climb":("normal",90,True),"discharge":("electric",80,False),"lava-plume":("fire",80,False),"power-whip":("grass",120,True),"cross-poison":("poison",70,True),"gunk-shot":("poison",120,True),"iron-head":("steel",80,True),"magnet-bomb":("steel",60,True),"stone-edge":("rock",100,True),"chatter":("flying",60,False),"judgment":("normal",100,False),"bug-bite":("bug",60,True),"charge-beam":("electric",50,False),"wood-hammer":("grass",120,True),"aqua-jet":("water",40,True),"attack-order":("bug",90,True),"head-smash":("rock",150,True),"double-hit":("normal",35,True),"spacial-rend":("dragon",100,False),"seed-flare":("grass",120,False),"ominous-wind":("ghost",60,False)}
MARGIN=0.5

PHYS_TYPES=("normal","fighting","flying","poison","ground","rock","bug","ghost","steel")
PRIORITY={"quick-attack":1,"mach-punch":1,"bullet-punch":1,"ice-shard":1,"shadow-sneak":1,"aqua-jet":1,"vacuum-wave":1,"extreme-speed":2,"feint":2,"fake-out":3,"sucker-punch":1}
MULTI={"double-kick":2,"bonemerang":2,"double-hit":2,"twineedle":2,"bullet-seed":3,"icicle-spear":3,"rock-blast":3,"arm-thrust":3,"pin-missile":3,"fury-attack":3,"fury-swipes":3,"barrage":3,"comet-punch":3,"double-slap":3,"spike-cannon":3,"bone-rush":3}
RECOIL=("brave-bird","double-edge","flare-blitz","wood-hammer","volt-tackle","take-down","head-smash","submission")

def eff(t, defs):
    m = 1.0
    for d in defs:
        m *= CHART.get(t, {}).get(d, 1.0)
    return m

def stage(n):
    return (2 + n) / 2.0 if n >= 0 else 2.0 / (2 - n)

def foe_stats(name):
    b = BASE.get(name, (80, 90, 80, 90, 80, 80))
    return {"hp": b[0] + 75, "atk": b[1] + 20, "def": b[2] + 20, "spa": b[3] + 20, "spd": b[4] + 20, "spe": b[5] + 20}

def damage(power, mtype, phys, atk_stats, atk_types, atk_stages, dfn_stats, dfn_types, dfn_stages, burned):
    if phys:
        a = atk_stats["atk"] * stage(atk_stages.get("attack", 0))
        d = dfn_stats["def"] * stage(dfn_stages.get("defense", 0))
        if burned:
            a *= 0.5
    else:
        a = atk_stats["spa"] * stage(atk_stages.get("sp_atk", 0))
        d = dfn_stats["spd"] * stage(dfn_stages.get("sp_def", 0))
    base = 22.0 * power * a / d / 50.0 + 2
    if mtype in atk_types:
        base *= 1.5
    return base * eff(mtype, dfn_types) * 0.925

def speed(stats, stages, status):
    s = stats["spe"] * stage(stages.get("speed", 0))
    return s * 0.25 if status == "paralysis" else s

def my_moves(me, foe, fstats):
    out = []
    for i, m in enumerate(me["moves"]):
        if (m.get("pp") or 0) <= 0:
            continue
        name = m.get("identifier", "")
        acc = (m.get("accuracy") or 100) / 100.0
        power = m.get("power") or 0
        e = eff(m["type"], foe["types"])
        if name in ("seismic-toss", "night-shade"):
            dmg = 50.0 if e > 0 else 0.0
        elif name == "dragon-rage":
            dmg = 40.0
        elif name == "sonic-boom":
            dmg = 20.0 if e > 0 else 0.0
        elif name in ("fissure", "horn-drill", "guillotine", "sheer-cold"):
            dmg = fstats["hp"] if e > 0 else 0.0
        elif power:
            dmg = damage(power * MULTI.get(name, 1), m["type"], m.get("category") == "physical", me["stats"], me["types"], me.get("stat_stages") or {}, fstats, foe["types"], foe.get("stat_stages") or {}, me.get("status") == "burn")
        else:
            dmg = 0.0
        out.append((i, name, dmg / fstats["hp"], acc, PRIORITY.get(name, 0)))
    return out

def foe_attacks(me, foe, fstats, info):
    # list of (fraction of my max HP, priority) for revealed and assumed same-type attacks
    known = []
    for k in (foe.get("known_moves") or []):
        name = k if isinstance(k, str) else k.get("identifier", "")
        name = name.lower().replace(" ", "-").replace("_", "-")
        if name in MOVES:
            known.append((name, MOVES[name]))
    attacks = []
    for name, (mtype, power, phys) in known:
        d = damage(power, mtype, phys, fstats, foe["types"], foe.get("stat_stages") or {}, me["stats"], me["types"], me.get("stat_stages") or {}, foe.get("status") == "burn")
        attacks.append((d / me["stats"]["hp"], PRIORITY.get(name, 0)))
    if len(known) < 4:
        phys = fstats["atk"] >= fstats["spa"]
        have = [v[0] for n, v in known]
        for t in foe["types"]:
            if t not in have:
                d = damage(85, t, phys, fstats, foe["types"], foe.get("stat_stages") or {}, me["stats"], me["types"], me.get("stat_stages") or {}, foe.get("status") == "burn")
                attacks.append((d / me["stats"]["hp"], 0))
    return attacks or [(0.25, 0)]

def duel(me, foe, fstats, free_hit):
    # Higher is better: positive means we are expected to win this one-on-one
    mine = my_moves(me, foe, fstats)
    foe_hp = max(foe.get("hp_percent", 100.0) / 100.0, 0.01)
    my_hp = me["current_hp"] / float(me["max_hp"])
    threat = max(a[0] for a in foe_attacks(me, foe, fstats, None))
    if free_hit:
        my_hp -= threat
    if my_hp <= 0:
        return -2.0
    dealt = max([x[2] * x[3] for x in mine] or [0.0])
    if dealt <= 0:
        return -1.5
    my_turns = max(1, -int(-foe_hp // dealt))
    foe_turns = max(1, -int(-my_hp // max(threat, 0.01)))
    faster = speed(me["stats"], me.get("stat_stages") or {}, me.get("status")) > speed(fstats, foe.get("stat_stages") or {}, foe.get("status"))
    if my_turns < foe_turns or (my_turns == foe_turns and faster):
        hits_taken = my_turns - 1 if faster else my_turns
        remain = max(my_hp - hits_taken * threat, 0.0)
        return 0.5 + remain
    hits_done = foe_turns if faster else foe_turns - 1
    return -1.0 + min(hits_done * dealt / foe_hp, 0.95)

RECOIL_FRAC={"brave-bird":1/3.0,"double-edge":1/3.0,"flare-blitz":1/3.0,"wood-hammer":1/3.0,"volt-tackle":1/3.0,"take-down":0.25,"submission":0.25,"head-smash":0.5}

def revealed_priority(me, foe, fstats):
    # (priority, fraction of my max HP) for revealed enemy priority attacks
    out = []
    for k in (foe.get("known_moves") or []):
        name = k if isinstance(k, str) else k.get("identifier", "")
        name = name.lower().replace(" ", "-").replace("_", "-")
        if name in MOVES and PRIORITY.get(name, 0) > 0:
            mtype, power, phys = MOVES[name]
            d = damage(power, mtype, phys, fstats, foe["types"], foe.get("stat_stages") or {}, me["stats"], me["types"], me.get("stat_stages") or {}, foe.get("status") == "burn")
            if d > 0:
                out.append((PRIORITY[name], d / me["stats"]["hp"]))
    return out

def choose_move(state):
    legal = state.get("legal_actions") or []
    if not legal:
        return {"action": "struggle"}
    moves = [a for a in legal if a.get("action") == "move"]
    switches = [a for a in legal if a.get("action") == "switch"]
    me = state["active_pokemon"]
    foe = state["opponent_active"]
    fstats = foe_stats(foe.get("species", ""))
    bench = dict((p["index"], p) for p in state.get("bench", []))
    forced = me.get("current_hp", 0) <= 0 or (not moves and switches)

    def score_switch(a, free_hit):
        p = bench.get(a.get("index"))
        if p is None or p.get("fainted"):
            return -9.0
        return duel(p, foe, fstats, free_hit)

    if forced:
        if switches:
            return max(switches, key=lambda a: score_switch(a, False))
        return legal[0]
    if not moves:
        return legal[0]

    options = my_moves(me, foe, fstats)
    legal_idx = dict((a.get("index"), a) for a in moves)
    options = [o for o in options if o[0] in legal_idx]
    if not options:
        return moves[0]
    foe_hp = max(foe.get("hp_percent", 100.0) / 100.0, 0.01)
    my_hp = me["current_hp"] / float(me["max_hp"])
    attacks = foe_attacks(me, foe, fstats, None)
    threat = max(a[0] for a in attacks)
    faster = speed(me["stats"], me.get("stat_stages") or {}, me.get("status")) > speed(fstats, foe.get("stat_stages") or {}, foe.get("status"))

    # Revealed enemy priority: can a knockout hit land before our move?
    enemy_first = revealed_priority(me, foe, fstats)
    def blocked(o):
        return any(d >= my_hp and (p > o[4] or (p == o[4] and not faster)) for p, d in enemy_first)
    normal_blocked = any(d >= my_hp for p, d in enemy_first)

    # R4. Lethal recoil only when nothing else on the team can damage this enemy
    def lethal_recoil(o):
        frac = RECOIL_FRAC.get(o[1])
        return frac is not None and min(o[2], foe_hp) * fstats["hp"] * frac >= me["current_hp"]
    lethal = [o for o in options if lethal_recoil(o)]
    if lethal:
        others = [o for o in options if o not in lethal and o[2] > 0]
        helpers = []
        for a in switches:
            p = bench.get(a.get("index"))
            if p and not p.get("fainted") and any(x[2] > 0 for x in my_moves(p, foe, fstats)):
                helpers.append(a)
        if not others and not helpers:
            hits = [o for o in lethal if o[2] > 0]
            if hits:
                return legal_idx[max(hits, key=lambda o: (o[2] * 0.95 >= foe_hp, min(o[2], foe_hp) * o[3]))[0]]
        else:
            options = [o for o in options if o not in lethal]
            if not [o for o in options if o[2] > 0] and helpers:
                return max(helpers, key=lambda a: score_switch(a, True))
            if not options:
                options = lethal

    # R1. Reliable priority knockout, checking revealed enemy priority
    enemy_prio = revealed_priority(me, foe, fstats)
    sure = []
    for o in options:
        if o[4] > 0 and o[2] * 0.95 >= foe_hp:
            if not any(d >= my_hp and (p > o[4] or (p == o[4] and not faster)) for p, d in enemy_prio):
                sure.append(o)
    if sure:
        return legal_idx[max(sure, key=lambda o: (o[3], me["moves"][o[0]].get("pp") or 0))[0]]

    # R2. Reliable knockout: accuracy first, then non-recoil, then remaining PP
    usable = [o for o in options if o[2] * 0.95 >= foe_hp and not blocked(o) and (o[4] > 0 or faster or threat < my_hp)]
    if usable:
        top = max(o[3] for o in usable)
        close = [o for o in usable if o[3] >= top - 0.05]
        pick = min(close, key=lambda o: (o[1] in RECOIL, -(me["moves"][o[0]].get("pp") or 0), -o[3]))
        return legal_idx[pick[0]]

    # R3. Preserve a fast or priority user instead of dying for little damage
    if switches and (normal_blocked or (not faster and threat >= my_hp)):
        prios = [o for o in options if o[4] > 0]
        valuable = me["stats"]["spe"] >= 110 or bool(prios)
        prios = [o for o in prios if not blocked(o)]
        can_ko = any(o[2] * 0.95 >= foe_hp for o in prios)
        best_p = max([min(o[2], foe_hp) * o[3] for o in prios] or [0.0])
        if valuable and not can_ko and best_p < 0.20:
            stay = duel(me, foe, fstats, False)
            safe = []
            for a in switches:
                p = bench.get(a.get("index"))
                if p is None or p.get("fainted"):
                    continue
                hit = max(x[0] for x in foe_attacks(p, foe, fstats, None))
                if hit < p["current_hp"] / float(p["max_hp"]) and score_switch(a, True) - stay > MARGIN:
                    safe.append(a)
            if safe:
                return max(safe, key=lambda a: score_switch(a, True))

    # 0. About to faint before moving: always use a priority move
    if normal_blocked or (not faster and threat >= my_hp):
        prio = [o for o in options if o[4] > 0 and o[2] > 0 and not blocked(o)]
        if prio:
            return legal_idx[max(prio, key=lambda o: min(o[2], foe_hp) * o[3])[0]]

    def move_value(o):
        v = min(o[2], foe_hp) * o[3]
        if o[2] >= foe_hp:
            v += 0.3 * o[3]
        if o[4] > 0 and not blocked(o) and (normal_blocked or (not faster and threat >= my_hp)):
            v += 0.5
        if blocked(o) and any(x[2] > 0 and not blocked(x) for x in options):
            return 0.0
        if o[1] in RECOIL:
            v -= 0.08 * min(o[2], foe_hp)
        return v

    best = max(options, key=move_value)

    # 2. Switch only when a bench Pokemon has a clearly better matchup
    if switches:
        stay = duel(me, foe, fstats, False)
        alt = max(switches, key=lambda a: score_switch(a, True))
        gain = score_switch(alt, True) - stay
        if stay < 0 and score_switch(alt, True) > 0 and gain > MARGIN:
            return alt
    return legal_idx[best[0]]
