/* Copyright (c) Sercan Külcü. Tüm hakları saklıdır. */
/* Türkiye yol ağı simülatörü (Veri Yapıları, Bölüm 14): Türkçe ve İngilizce sayfa bu dosyayı ortak kullanır.
   81 il merkezi düğüm, 225 yol ağırlıklı kenardır. Uzunluklar: Karayolları Genel Müdürlüğü, 3 Mart 2026.
   İl sınırları: Natural Earth (kamu malı). Sayfa Dijkstra, Yen ve BFS ile yolları, BFS ve DFS ile bütün ülkeyi gezer, üç yöntemle de turu bulur. */
(function (global) {
  "use strict";
  /* plaka sırasıyla il adları ve merkezlerin haritadaki yeri */
  var NAMES = ["Adana","Adıyaman","Afyonkarahisar","Ağrı","Amasya","Ankara","Antalya","Artvin","Aydın","Balıkesir","Bilecik","Bingöl","Bitlis","Bolu","Burdur","Bursa","Çanakkale","Çankırı","Çorum","Denizli","Diyarbakır","Edirne","Elazığ","Erzincan","Erzurum","Eskişehir","Gaziantep","Giresun","Gümüşhane","Hakkari","Hatay","Isparta","Mersin","İstanbul","İzmir","Kars","Kastamonu","Kayseri","Kırklareli","Kırşehir","Kocaeli","Konya","Kütahya","Malatya","Manisa","Kahramanmaraş","Mardin","Muğla","Muş","Nevşehir","Niğde","Ordu","Rize","Sakarya","Samsun","Siirt","Sinop","Sivas","Tekirdağ","Tokat","Trabzon","Tunceli","Şanlıurfa","Uşak","Van","Yozgat","Zonguldak","Aksaray","Bayburt","Karaman","Kırıkkale","Batman","Şırnak","Bartın","Ardahan","Iğdır","Yalova","Karabük","Kilis","Osmaniye","Düzce"];
  var XY = [[1010,688],[1318,586],[514,453],[1813,325],[1063,200],[755,296],[531,702],[1686,130],[233,574],[237,334],[455,268],[1548,437],[1716,501],[625,190],[488,591],[360,262],[85,267],[833,207],[972,214],[363,583],[1520,566],[100,63],[1415,465],[1444,321],[1628,301],[512,317],[1224,678],[1329,166],[1443,226],[1885,610],[1098,794],[515,586],[939,714],[349,152],[160,498],[1819,207],[850,103],[1028,458],[169,56],[890,401],[451,184],[715,571],[455,365],[1321,507],[190,473],[1178,610],[1573,646],[287,658],[1651,457],[947,471],[944,558],[1276,156],[1551,151],[499,186],[1115,115],[1698,563],[993,16],[1187,321],[199,156],[1138,246],[1467,154],[1450,406],[1371,666],[396,463],[1848,489],[957,311],[644,94],[876,505],[1519,252],[792,664],[822,307],[1614,569],[1752,618],[701,70],[1777,139],[1916,298],[382,200],[730,127],[1197,725],[1107,678],[578,175]];
  /* yollar: iki il ve km */
  var ROADS = [[31,14,29],[44,34,37],[53,40,37],[51,27,43],[80,13,47],[78,26,63],[76,40,65],[38,21,67],[80,53,68],[76,15,69],[32,0,70],[70,5,74],[67,49,76],[68,28,76],[45,26,78],[42,25,79],[49,37,79],[60,52,79],[25,10,80],[50,49,80],[48,12,81],[71,55,86],[77,73,86],[73,66,88],[74,35,89],[79,0,89],[18,4,91],[49,39,92],[46,20,94],[60,28,94],[15,10,95],[55,12,95],[42,2,97],[43,22,97],[47,8,98],[71,20,99],[53,10,100],[72,55,100],[77,66,101],[70,17,104],[79,45,105],[36,17,106],[65,18,108],[67,39,108],[70,39,109],[42,10,110],[48,11,111],[59,57,111],[62,1,111],[59,4,112],[63,2,112],[40,33,113],[65,39,113],[67,50,113],[77,36,113],[80,66,113],[74,7,117],[69,41,118],[14,6,121],[79,26,123],[19,8,124],[58,38,124],[68,24,125],[76,10,125],[79,30,127],[34,8,128],[50,37,128],[61,23,128],[17,5,131],[31,6,131],[54,4,131],[58,33,131],[60,27,132],[39,37,133],[71,12,133],[77,13,134],[75,35,135],[28,23,136],[44,9,138],[63,42,138],[62,26,139],[25,2,140],[61,22,140],[20,11,141],[22,11,141],[70,65,143],[75,3,144],[61,11,145],[78,30,146],[54,51,147],[67,41,147],[52,7,148],[58,21,148],[71,46,148],[47,19,150],[26,1,151],[15,9,152],[22,20,152],[44,8,152],[63,19,153],[18,17,155],[53,15,156],[68,23,157],[64,12,159],[79,78,159],[56,54,161],[28,27,162],[45,1,162],[14,2,166],[19,14,167],[31,2,167],[31,19,169],[63,14,169],[70,18,169],[63,31,170],[54,18,172],[69,50,175],[45,30,176],[73,13,176],[24,11,177],[62,20,177],[59,18,178],[56,36,181],[58,16,181],[73,36,181],[24,3,182],[42,15,182],[43,1,186],[62,46,188],[13,5,190],[24,23,191],[72,29,191],[16,9,192],[36,18,192],[77,17,192],[24,7,194],[30,26,194],[63,44,195],[64,29,195],[71,11,195],[20,1,196],[30,0,196],[65,37,197],[72,46,198],[50,32,200],[57,37,202],[20,12,204],[35,24,205],[44,19,206],[50,0,207],[38,33,209],[69,67,212],[35,3,214],[59,51,215],[77,5,216],[65,59,219],[19,2,221],[45,43,222],[75,64,222],[63,9,224],[67,5,224],[19,6,226],[41,2,226],[42,9,227],[65,57,228],[74,24,230],[21,16,231],[33,21,232],[17,13,233],[25,5,233],[64,3,233],[69,32,233],[12,3,237],[61,24,239],[68,52,239],[47,14,240],[50,41,240],[43,26,241],[57,43,244],[38,16,245],[48,3,246],[52,24,249],[70,41,249],[57,23,253],[45,37,254],[5,2,255],[56,4,256],[41,5,259],[67,32,261],[56,18,265],[41,31,266],[66,5,266],[59,37,267],[67,0,268],[16,15,270],[48,24,270],[41,6,271],[19,9,285],[57,27,292],[54,36,296],[57,51,307],[47,6,309],[59,23,309],[70,59,309],[44,42,314],[57,45,326],[34,16,327],[43,37,335],[75,12,336],[41,25,337],[37,4,341],[48,35,347],[18,13,348],[49,4,355],[41,0,357],[59,28,370],[23,4,375],[69,6,376],[48,29,379],[31,5,383],[59,45,391],[68,59,391],[21,15,428],[57,0,428],[32,6,469]];
  /* 81 ilin en kısa turu: kesin çözüm, 9.866 km (yollar değişirse yeniden hesaplanır) */
  var BEST = [5,17,70,39,65,18,4,59,57,37,49,50,67,41,69,32,0,79,30,78,26,45,1,62,46,20,71,55,72,29,64,12,48,11,22,43,61,23,28,68,24,3,75,35,74,7,52,60,27,51,54,56,36,77,73,66,80,13,53,10,15,76,40,33,58,38,21,16,9,44,34,8,47,19,6,14,31,63,2,42,25];
  var LAND = ["M1074 705l-14 14-12 1-8 6 0-3-3 8 5-2 2-5 2 3 4-1-9 5-1 5 9-8-8 14-6 2-7-4-2 2 6 2-9-2-10 8-43-25 14-9-2-23 3-8-15-8-3-21-12-19 0-10 8-12-4-17 3-5 21 0 13-14 18 2 23 7 5-2-2-25 38-27 18-32 12-8 9-3 5 3 11 18-9 14-8 32-2 13 4 20-8 8-18 1-18 39 3 20 9 1 4 5 1 7-4 15-5-1-10 11z","M1249 619l-17-9-4-6 0-8 15-17 59-11 6-6 3-13 8-4 14-19 20 0-5 12 24 5 22-6 10-8 3 2 8-4 3 4-1 14-5 4-12 6-4 10-6 2 0 11-6 0-3 5 6-2 2 6-8 2 3 4-13 2 8 6-24 4-15 17-23 3-1 3-7 1-1 4-10-5-6 1-20-12z","M446 460l21-13 16-37 13-5 7-11 19 16 8-3 17-14 10 7 31-17 12 20 8 6 26 0-3 12 5 4-1 6-11 19-1 16-17 20-19 12-16-12-33 32-26 11-31 27-7 24-15 5-18 2-6-9-13-4 0-13 39-32-1-9-14-22-14-3z","M1959 335l-7 31-10 4-12-4-12 2-5 3 4 5-15 4-21-4-13 5-9-2-18-12-8-1-8 9-13 3 0 4 8 4 0 13-15 8-19 5-17 9 2-31-15-19-7-16 3-5 3-29-14-6-9-10 15-2 15-9 21 4 31-9 27 3 3 22 5 2 14-7 10 3 9 12 16 6 1 4 36 3 19-4z","M986 142l32 9 7-1 25 20 38 3 9-6 9-14 21 18-4 5 9 12-6 14-4 7-9 2 0 6-18 11-14-7-17-1-13 22-14 8-7 12-16-1-3-5 1-13 10-16 2-15-2-6-31-9-6-6-5-13z","M718 193l16 1 31 14 32 35 8-1 3-8 23 8-4 43-19 5-11 34 3 11 11 15 4 19 8 16 2 8 24 18 17 5-1 5-3 9 4 19-13 10-9 0-27 10-10-21 1-30-6-13-22-14-7 3-3 13-16-7-19 17-8-4-12 9-21-9-20 2-23-17 18-14-6-9 1-20-3-10-7-7-5-14 3-15-12-11-3-14-9-2-22 2-5-4-14 0-6 4-11-3-15 4-8-17 15-13 6-23 19 9 18-2 15 7 35-6 28-10 15 2 8-4 8-13-3-18z","M724 810l-21-12-27-41-9-8-21-6-8-7-38-16-4-6-41-6-17 1-10-6-8 7-4 8 0 34-10 16 5 8-12 19-2-9-16-5-7 1-5 8-7-2-6 5-17 4-5 7-6-4-5 6-3-9-6 0 4-1-21-5-1-5-6 5-10-8 5-4 6-19 12-2 0-8 10-8 1-16 11-26 11-9 11-26 19-9 22-8 6 1 9 9 32 0 19-20 9 4 27-11 6 1 13 11 37 6 22 17 13 15 18 13-4 10 2 4 14 6 1 18 8 19 13 13-1 22z","M1751 96l9 32-3 9-18 14-6 13-27 2-6 4-1 11-14 28-17-7-26 11-7-6 3-20-25-8 27-35-13-13-6-18 21-11 4-9 8-8 12 5 7-2 0 4 11 5 14-11 8 3 14-2z","M187 633l-8 6 1 2-9 3-6-3 4-7 0-9-5 1 3-17-20-9 1-3 21-5 3-5-2-12 3-5 15-4 13-8 31 1 24-7 20 0 32-11 14 0 9 14 2 13-4 8 6 9 7 2 1 7-7 2-11 13-15 1-2 5 5 10-14-2-22-12-13 15-13 1-26-2-26-10z","M205 245l23 0 9-9-9-1-11-14 7-5 29 8-14 10 1 3 31-3-11 14 5 9-4 10 6 14 8 7 4 13 27 20 8 2 5-4 4 13 7 6 14 0 6 4-8 26-8 14-15 7-1 11-9-1-14 6-12 1-16 8-5-1-14-23-14 0 5-11-3-4-22-1-17-8-8 4-7-10-6-1-25 15-6 8-23 16-6-12-11-2 4-5-1 2 3 2 15-15-1-5 13-7 2-10-6-3-6 4-17 0 3-21 14 0 20-11 11-1 15 4 17-10 5-16-4-4 5-17-8-7 15-12zM222 204l-14 6-7-3-1-5 11-3zM214 226l-8-2 3-4z","M522 243l12 22-11 0-8 7-7 20-16 6-9 10-1 13-11 15-20 4-23-14-6-9 2-17 11-1-10-16 0-7 3-13 12-14-4-11 3-11 12-11 15 19 9 3 26-3 8 7z","M1554 348l6 2 10 1 15-8 13 12 14 4 9 13-3 8 11 31-12 25 10 20-37 18-37-1-6 3-3 13-17 2-1-12-6-8 5-15 7 2 4-14-11-22 12-25-3-7-36 18 4-35 14-2 2-4 14-6 5-7 7 1z","M1769 421l17-9 19-5 3 17 12 8 5 6-3 10-14 12-13 22-20 13 5 34 6 2-6 12 0 14-7 5-24-16-19-7-20-15-18 6-22-5-6-41-9-3 17-8 18 1 7-4 11-11-4-11 2-4 9 0 5-10 16-6 17 2z","M718 193l-7 4 3 18-8 13-8 4-15-2-28 10-35 6-15-7-18 2-19-9-6 23-15 13-13-3-12-22 2-5-5-11 10-16 14-3 0-13 7-5 25 3 12 5 10-2 8-5 4-17 5-4 23-4 5-6 2-12 36 3 14 2 0 8 22 10 4 11z","M441 587l18-2 3 8 4 1 26-19 18 19 14 1 7 4 13 29 7 3 3 7-19 20-32 0-9-9-6-1-22 8-19 9-11 26-11 9-9-13-13 2-5 7-4-2 0-15 2-14 18-33-3-3-2-18 13-7 3-6z","M271 234l29 0-3 3 9-2 12 4 12-5 27 5 6-9 6-1-9-6-9 2 0-14 26 8 7-1 6-7 7 1 12 2 26-9 14 5 2 6-12 11-3 11 4 11-12 14-3 13 0 7 10 16-11 1-10 2-14-4-5 3-8 24-5 4-3 15-6 3-15 0-8-5-6-4-14 0-7-6-4-13-5 4-8-2-27-20-4-13-8-7-6-14 4-10-5-9z","M142 212l-29 15-9 14-27 20 4 6-15 12-8 1 12-23-6-14 36-22 11-2 7-7 5 0 5-5-5-8 0-9 15 2zM111 347l-44 12-18-1 9-24-1-39 5-9 6 2 10-8 6-18 10-3 24-26 27 2 10-8 20-2 5 7-4 1 5 5 11 6 13 1-1 7-15 12 8 7-5 17 4 4-5 16-17 10-15-4-11 1-20 11-14 0zM50 309l-1 7-10-6zM43 265l-2 4-24 5-10-3 10-11 17-5 5 3-1 8z","M720 182l23-15 5-8 14-1 10-6 4-11 4 5 13 1 18 12 44-19 2 6-7 11 4 7 13 7 9 1 5 9-3 16 10 37-7 12-12 6-38-10-23-8-3 8-8 1-32-35-31-14-16-1z","M922 112l38 15 5-9 9 24 12 0-6 36 5 13 6 6 31 9 2 6-2 15-10 16-1 13-14 2-2 16-11 8-13-2-16 8-19 2-16-3-42 13 5-20-1-7-8-5-5-16 12-6 7-12-10-37 3-16-5-9 23-7 3-7-6-5-1-7 21-33z","M322 541l9-2 5-16 10-2 12 4 11-3 7 4 13-1 7-8 19-1 3-3 1-16 13-2 14 3 14 22 1 9-39 32 0 13 13 4 6 9-16 11-3 6-13 7 2 18 3 3-18 33-2 14-5 4-2 13-6 4-16-6-5-19-19-17-7-1-8-17-11-3-2-12-5-10 2-5 15-1 11-13 7-2-1-7-7-2-6-9 4-8-2-13z","M1627 456l12 12 0 11 5 4 0 5-18 10-4 19 0 22-8 23-10 11 4 13-7 3-48 2-6 10-8 0-28 19-15 18-12-23-4-34-9-5-2 3-5-2-29-22-15-1-8-5 5-4 1-14-3-4-8 4-3-2 4-12-4-8 14-3 18 3 15-5 16 0 7-3 6-13 5-1 8 5 34-1 17-2 3-13 6-3 37 1z","M129 23l7 42-13 39 3 6 2 21-12 31 7 28 0 9-18 3-11 5-6-2-34 2-4-1-5-17 8-1 11-14 1-7 1 2 3-5 4 2-1-2 7-6-3-3 4-5-5-6 0-23 9-3 14-11 5 3 4-4-4-34-2 3-11-8 1-4-15-5 0-10 5-3 15-1 2-13 6-7z","M1498 408l36-18 3 7-12 25 11 22-4 14-7-2-5 15 6 8 1 12-34 1-8-5-5 1-6 13-7 3-16 0-15 5-18-3-14 3-16 2-15-15-13 3-23-8-10-8-2-8 4-8 7-5 3-8 15 0-4-32 2-4 8 0 6-2 4 6-2 11 5 5 28-2 41 17 5-6 28-5 9-13 1-18z","M1367 280l18-2 35 19 19 5 18 0 17-6 9-11 16-2 9-5 17 3-4 15 24 3 6 9 2 10 14 11-7 21-6-2-40-5-19 7-14-5-16 9-24 3-16-3-19 4-31 18 1 11-8 3-1 8-4 2 3 16-6 2-11-11-23-6 3-8-3-25 9-8-11-14 4-19 7-11 8-3 1-3-2-3-14 2-1-4 4-11 4-3 10 5 10-5 10 1z","M1749 355l-24 9-5 17-12 10-13 2-8 6-18-4-23-24-8-2-17 3-9-13-14-4-13-12-15 8-10-1 7-21-14-11-2-10-6-9-24-3 4-15 21 2 9-8 19-8 5-8 0-3-23-7-4-32 12-10 14-4 3-7 13-3 19-14 25 8-3 20 7 6 26-11 17 7 14-28 1-11 6-4 27-2 2 10 25 33-3 10 3 13-37 18-3 7 8 11 12 3 14 11 8 14-15 9-15 2 9 10 14 6-3 29z","M534 265l13 3 8 17 15-4 11 3 6-4 14 0 5 4 22-2 9 2 3 14 12 11-3 15 5 14 7 7 3 10-1 20 6 9-18 14-3 10-14 1-26 0-8-6-12-20-31 17-10-7-17 14-8 3-19-16-2-9-10-14-4-18-16-17 11-15 1-13 9-10 16-6 7-20 8-7z","M1291 711l-52 21-26-18-4 2-12-14-15-7-7-10-5 12-21 15-22-18 28-42 13-6 5-7 5 4 3 12 8 2 15-13 40-8 5-3 0-14 23-2 20 12-6 1-14 23 3 4-3 4 3 19 11 2-1 7 8 15z","M1300 159l35 6 19-8 9 3 20-11 25-5-4 23 3 17-12 2-12 10 0 7-7 8 0 12 3 4 12 3 8 6-1 4-15 11 2 27-18 2-21-9-10 3-19-11-12-46-10-10 2-20-2-13z","M1479 212l3 40-5 16 6 17-9 11-17 6-18 0-19-5-35-19-2-27 15-11 1-4-8-6-12-3-3-4 0-12 7-8 0-7 12-10 12-2 4 2 4-4 13 17 24 10 9 0 6-9z","M1845 648l5-22-5-16 3-20 34-5 22 1 5-3 7-15 17 0 2 3 15 2 7 8 0 5 7-2 10 9-6 11 5 6-3 19 25 20-5 11 1 10-3-4-13-1-16 13-12 5-6 10-5-2-6-14 8-12-7-14-20-4-10 11-9 4-7-4-27-2z","M1149 712l-6 10-7 36 6 14-1 6 7 3 2 9-20 2-3 3-8-3-1 31-7-1-3 6-7 1-6 17-14-6-3-8-7 1 7-13-20-38 14-20 27-20 4-8-2-17-11-15-7-4-9 7-2-8 10-11 5 1 18-1 12 8 10 0z","M587 498l3 10 36 33-1 4-18 9-2 9 3 21-5 13-8 6 4 14-3 15-6-1-27 11-9-4-3-7-7-3-13-29-7-4-14-1-18-19-26 19-4-1-3-8 15-5 7-24 31-27 26-11 33-32z","M970 725l-4 1-5-8-12-6-19 8-29 24-10 15-10 8 0 11-8 4-5 12-2-11-7-3-7 11-10 7-2 6-4-8-10 9-10-4-25 5-6-2-7 7-15-3-15 11-13-3-11-6 8-24 1-22 19 0 22-4 5-12 11 3 3-4-20-15-6-17 13-6 6 4 7-14 14-9 41-6 25-13 15-3 35-21 3-6 22-6 7 2 12 19 3 21 15 8-3 8 2 23z","M270 82l19 12 55 24 21 4-8 10 4 4-9 17-17 6-24-2-2-12-5-3 4 7-2 6-11-7-27-5-3-18 4-19-3-18zM380 170l-24-14-2-6 6-6 3-9-3-2 11-10 74 11-4 16-18 10-3 6-6-2-8-11-6 0z","M173 570l1-6-4-8-10 1-17-11-12 3-3-12-6-4-1-7-13 2-5 13-2-6-2 3-3-3 0-4-11-6 0 3-3-8-4 4-12-6 8-6-2-7 3-1-1 6 8 2-1-3 10-3-3-8 4 3 3-4-8-5-5 2 2-4-6-20 7-6 9 4 13 17 1 7-5 1 0 6 8 15 3-3-3-8 4-6 9 10 23-7 8 1 8-6-15-2-9 4-4-8-9-7 8 5-6-6 2-6-6 0-8-7 4-2-4-8 11-4 8 3 4-5-4-6 4-2 2 3 0-5 11-6-2-7-6 3-6-3-6 4-7-5-1-10 9-6-11-14 23-16 6-8 25-15 6 1 7 10 13 39-4 10-19 12-3 15-6 8 9 19 6 5 21 1 5 10 15 9 8 12 5-1 4-9 5 1 11 1 7 12 14-3 16 5 12 25-32 11-20 0-24 7-31-1-13 8z","M1854 139l2 12 18 12 9 22-2 21-5 11-10 7 7 7-3 10 8 11 5 13-7 4 1 4-32 9-4 10-27-3-31 9-21-4-8-14-14-11-12-3-8-11 3-7 37-18-3-13 3-10 24-3 6-36z","M748 39l55-21 92 7 1 8-9 18 41 7 6 8-12 18 0 28-6 1-21 33 1 7 6 5-3 7-23 7-9-1-13-7-4-7 7-11-2-6-44 19-18-12-13-1-4-5-3-4-11-4-2-14 11-16 10-2-6-18-8-6-14 4-3-4-1-10 7-4z","M996 579l3-15 5-3-6-30-17 0-6-7-7-20 16-25 0-18-12-20 8-25 23 3 50-30 9-13 10 3 3 6 17 9 35 1 11 5 19-3 17 6 4 12-20 60-25 37-11-18-5-3-9 3-12 8-18 32-38 27 2 25-5 2-23-7z","M270 82l-4 6-58 10-9 14-12 6-17-13-44 5-3-6 13-39-7-42 10-2 11-12 14 3 6-5 7 3 25 23 7-7 8-2 13 3 0-6 21 3 3 11-7 0-1 9 13 26z","M865 421l1-5-17-5-24-18-2-8 12-20 17-13 12-25 16-16 10 4 11 11 13 1 18 27 10 3 7 11-14 0 2 28 6 10-5 6-24 11-1 17-4 1-12-10-14 3-6-8z","M445 134l29 0 12-9 16 6-4 10 2 7 7 1-2 13-17 0 3 4-6 7-9 28-27 9-14-5-26 9-12-2 1-17 7-5 6 5 21-4 17 1 2-3-1-3-16 1-12-4-30 3-6-9-6 2 4-4-4-5 20-17 6 0 8 11 6 2 3-6 18-10z","M817 469l-10 15-11 43 9 24 7 9 9 4 37-4 24-7 7 2 5 12 10 4 15 22 1 7-6 13-1 10 13 18-3 6-35 21-9-18-27-29-2-17-15-2-13 14-52 11-40 51-2 14 13 3 1 8-30 29-1-18-14-6-2-4 4-10-18-13-13-15-22-17-37-6-13-11 3-15-4-14 8-6 5-13-3-21 2-9 18-9 1-4-36-33-3-10 19-12 17-20 1-16 11-19 1-6-5-4 3-12 14-1 3-10 23 17 20-2 21 9 12-9 8 4 19-17 16 7 3-13 7-3 22 14 6 13-1 30z","M424 300l-2 17 6 9 23 14 20-4 16 17 4 18 10 14 2 9-7 11-13 5-16 37-21 13 0-14-5-5-16-5-12 3-5 14-26 4-20-5-5 5-5-29-8-15-19-5-7-8 1-11 15-7 8-14 8-26 8 5 15 0 6-3 3-15 5-4 8-24 5-3 14 4z","M1326 401l23 6 11 11-8 0-2 4 4 32-15 0-3 8-7 5-4 8 2 8 10 8 23 8 13-3 15 15 16-2 4 8-4 12-10 8-22 6-24-5 5-12-20 0-14 19-8 4-3 13-6 6-59 11 23-61-5-9-29-14-23-3-1-8 6-10 31-26 1-5-4-18 2-5 5-1 8 4 9-2 15-8 23-2z","M318 400l7 8 19 5 8 15 5 29-20 18 1 4 5 4 1 13-8 18 10 7-10 2-5 16-9 2-14 0-12-25-16-5-14 3-7-12-11-1-5-1-4 9-5 1-8-12-15-9-5-10-21-1-6-5-9-19 6-8 3-15 19-12 4-10-13-39 8-4 17 8 22 1 3 4-5 11 14 0 14 23 5 1 16-8 12-1 14-6z","M1133 512l25-37 14-4 19 5 23-2-6 10 1 8 23 3 29 14 5 9-23 61-15 17 0 8 4 6 17 9 0 14-5 3-40 8-15 13-8-2-3-12-5-4-5 7-13 6-10-12-7-4-26 6-9-21 7-12 0-10 8-8-4-20 2-13 8-32z","M1693 668l-43 10-29 2-32-8-19 3-31 13-16 11-4-3-10-17 0-13-11-12-2-16 15-18 28-19 8 0 6-10 48-2 7-3 4 1 8 10 7 15 11 7 16-3 26-23 8 4 6 24-1 9-22 15 2 5 18 10z","M380 783l-17-13 4-3-4-8 3-3-1-8-10 1 3-10 7-2-2-4-16-11-9 11 2 5 1-6 2 2-3 7-5 1 2-5-10-8-9 1-1-4-3 3-1-16-1 0-1 3-5-4-2 5-4-2-4-11-8 4 5 3-3 6-8-4 0 3-4 0 4-5-6-2-1 11 5 6-6 0-21 21-6 0-2-5 8 0 6-6-5 1-1-7-1 3-6-3 15-4-3-4 3-3 2 2-3-6-6 5-13 3-21-2-5 13-12-3-8 4-11-4-2-4 6 0 4-6 17-1 4-6 11 4 15-4 13 4 3-4-5-3 0-3 5-2-3-6 4-2-2-1 12 1 1 2-1-4 3 1 2-9 4 2 9-6-3-2-19 2-1 3-13-3-21 5-23 0 0 3-9-3-4-4-4 0-2 4 0-4-5 2-3 7-4-1-4-13 7-6-4-2 7 0 0-5 2 4 4-3 10 8 10-5-5-8 7-1-2 3 4-3-1-11-9 7-1-5-4 2 3-10-2-2-3 5-5-3 0-5 4-4-4-3 12-18 26 10 26 2 13-1 13-15 22 12 14 2 2 12 11 3 8 17 7 1 19 17 5 19 16 6 6-4 2-13 5-4 0 15 4 2 5-7 13-2 9 13-11 26-1 16-10 8 0 8-12 2-6 19z","M1749 355l7 16 15 19-2 31-16 9-17-2-16 6-5 10-9 0-2 4 4 11-11 11-7 4-18-1-17 8-11 2-5-4 0-11-12-12-10-20 12-25-11-31 3-8 17-3 8 2 23 24 18 4 8-6 13-2 12-10 5-17z","M924 503l-14-11 2-20-16-4-2-7 5-13-2-17 12 10 4-1 1-17 24-11 5-6-6-10-2-28 14 0 5 1 12 22 8 5 6 20-8 25 12 20 0 18-16 25-11 4-13-7z","M926 641l-13-18 1-10 6-13-1-7-15-22-10-4-5-12 35-52 20-2 13 7 11-4 7 20 6 7 17 0 6 30-5 3-3 15-13 14-21 0-3 5 4 17-8 12 0 10-7-2z","M1200 134l16 1 23 14 9-2 8-12 3 3 7-1 0 9 11 10 9-1 14 4-5 15 2 13-2 20 10 10-16 6-1 9-10 1-10 10-12-6-6-11-5-15-14-1-24-16-28-3-26-11 1-8 13-3 17-13z","M1533 155l11-8 7 2 16-8 15-14 10 1 29-15 6 18 13 13-27 35-19 14-13 3-3 7-14 4-12 10-9-5 4-15z","M502 131l28 6 5 4 21 2 1 8-10 13 5 22-2 4-7 5 0 13-14 3-10 16 5 11-2 5-13-1-8-7-26 3-9-3-15-19-2-6 27-9 9-28 6-7-3-4 17 0 2-13-7-1-2-7z","M1029 68l12 1 35-14-3 4-1 8 6-11 7 4 9 14 0 18 28 27 5 3 7-3 11-15 14 1 24 9 6 15 11 5-16 22-17 13-13 3-6-6-6 0-15 5-21-18-9 14-9 6-38-3-25-20-7 1-32-9-12 0-9-24 6-8 17-10 8 14 11 5 22-3-5-32z","M1786 531l23 4 2 20-5 26 4 10-1 7-6 7-61-11-14 0-8 8-32-5-8-4-6-12-19-8-11-11-1-9 3-6 12-3 12-19 22 5 18-6 20 15 19 7 24 16 7-5 0-14z","M895 25l12 2 16-4 27 4 15-8 6-12 8 1 6 8 9-2 5 3-10 2-3 11 14 22 29 16-5 16 5 32-22 3-11-5-8-14-17 10-6 8-5 9-38-15 0-28 12-18-6-8-41-7 9-18z","M1305 217l12 46 19 11 10-3 21 9-2 12-10-1-10 5-10-5-4 3-4 11 1 4 14-2 2 3-1 3-8 3-7 11-4 19 11 14-9 8 3 25-3 8-22 10-23 2-15 8-9 2-8-4-5 1-2 5 4 18-1 5-31 26-23 2-19-5-14 4 20-60-4-12-17-6-19 3-11-5-35-1-17-9-3-6-10-3 21-26 17-15 2-14-12-23 41-6 15-6 11-24 3-2 61-7 18-8 11-19 6 11 12 6 10-10 10-1 1-9z","M268 143l-17 5-8 10-21-6-22 3-10 21-15 17-11 10-14 3-8 6-4-20-15-2-7-28 12-31-2-21 44-5 17 13 12-6 9-14 58-10 3 18-4 19z","M1154 172l-1 8 26 11 28 3 24 16 14 1 5 15-11 19-18 8-61 7-3 2-11 24-15 6-41 6-5-9 0-13-4-4-13 4-23 0-15-14 7-12 14-8 13-22 17 1 14 7 18-11 0-6 9-2 4-7 6-14-9-12 4-5 15-5 6 0z","M1408 144l13 3 16-8 6 1 15 13 10-2 17 9 11-4 13 8 24-9 14 42-4 15 2 3-4 2-26 2-17-3-14-10-5 6-12-12-6 9-9 0-24-10-13-17-4 4-4-2-3-17z","M1554 348l-10 7-7-1-5 7-14 6-2 4-14 2-4 35-13 3-1 18-9 13-28 5-5 6-41-17-28 2-5-5 2-11-4-6-3-16 4-2 1-8 8-3-1-11 31-18 19-4 16 3 24-3 16-9 14 5 19-7z","M1291 711l2-7-8-15 1-7-11-2-3-19 3-4-3-4 14-23 6-1 6-1 10 5 1-4 7-1 1-3 23-3 15-17 24-4-8-6 13-2-3-4 8-2-2-6-6 2 3-5 6 0 0-11 6-2 4-10 12-6 8 5 15 1 29 22 5 2 2-3 9 5 4 34 12 23 2 16 11 12 0 13 10 17 4 3-51 24-55 11-21-6-32 1-21-18-25-9-10-1z","M446 460l-14 35-13 2-1 16-3 3-19 1-7 8-13 1-7-4-11 3-12-4-10-7 8-18-1-13-5-4-1-4 20-18 5-5 20 5 26-4 5-14 12-3 16 5 5 5z","M1917 376l3 18 12 11-5 21 6 12 7 4-3 25 6 5-1 32 7 2 5-2 5 6-9 11-1 14-14 22-2 11-17 0-7 15-5 3-22-1-34 5-10 1-20-5-8 5-4-10 5-26-2-20-23-4-6-2-5-34 20-13 13-22 14-12 3-10-5-6-12-8-3-17 15-8 0-13-8-4 0-4 13-3 8-9 8 1 18 12 9 2 13-5 21 4z","M1030 262l15 14 23 0 13-4 4 4 0 13 5 9 12 23-2 14-17 15-21 26-9 13-50 30-23-3-6-20-8-5-12-22-5-1-7-11-10-3-18-27-13-1-11-11-10-4-2-11 42-13 16 3 19-2 16-8 13 2 11-8 2-16 14-2 3 5z","M597 134l6-7 0-16 76-37 12 8 6 16-2 12-9 11-6 30-36-3-25-2z","M865 421l12 5 6 8 14-3 2 17-5 13 2 7 16 4-2 20 14 11-35 52-7-2-24 7-37 4-9-4-7-9-9-24 11-43 10-15 27-10 9 0 13-10-4-19z","M1525 281l-17-3-9 5-16 2-6-17 5-16-3-40 5-6 14 10 17 3 26-2 4-2-2-3 9 5 4 32 23 7 0 3-5 8-19 8-9 8z","M888 668l-15 3-25 13-41 6-14 9-7 14-6-4-13 6 6 17 20 15-3 4-11-3-5 12-22 4-19 0-13-13-8-19 30-29-1-8-13-3 2-14 40-51 52-11 13-14 15 2 2 17 27 29z","M823 385l-8-16-4-19-11-15-3-11 11-34 19-5 4-43 38 10 5 16 8 5 1 7-5 20 2 11-16 16-12 25-17 13z","M1644 483l11-2 9 3 6 41-12 19-12 3-3 6 1 9 11 11 19 8 6 12-26 23-16 3-11-7-7-15-8-10-4-1-4-13 10-11 8-23 0-22 4-19 18-10z","M1693 668l-2-8-18-10-2-5 22-15 1-9-6-24 32 5 8-8 14 0 61 11 6-7 1-7 8-5 20 5 10-1-3 20 5 16-5 22-9-1-16-8-19 7-17-8-6 3-16 28-21 5-1-18-6-6-7 0-1-5-17 17z","M679 74l13-17 14-3 23-12 19-3 8 24-7 4 1 10-16 10-4 10-13 10-22 3 2-12-6-16z","M1854 139l-64 29-6 36-24 3-25-33-2-10 6-13 18-14 3-9-9-32 9-8 5-12 22 0 1 5-4 5 6 5 4-4 14 16 19 11-8 6 7 1 6 10 16-2 5 4z","M1959 335l-5-2-19 4-36-3-1-4-16-6-9-12-10-3-14 7-5-2-3-22 4-10 32-9 26 11 12 2 8-3 23 0 20 13 8 14 10 5 12 21-23-18-14 10z","M351 225l-21-7 2-5 20-12 31-3 11-5 4 2-1 17-7-1-6 7-7 1-26-8z","M720 182l-4-11-22-10 0-8-14-2 6-30 9-11 22-3 13-10 4-10 16-10 3 4 14-4 8 6 6 18-10 2-11 16 2 14 11 4 3 4-4 11-10 6-14 1-5 8z","M1239 732l-8 5-21-3-15 1-5 4-4-3 0-8-5-7-32-9 21-15 5-12 7 10 15 7 12 14 4-2z","M1110 599l0 10-7 12 9 21 26-6 7 4 10 12-28 42-10 0-12-8-18 1 4-15-1-7-4-5-9-1-3-20 18-39z","M556 143l29-2 12-7 22 12 25 2-2 12-5 6-23 4-5 4-4 17-8 5-10 2-12-5-25-3 2-4-5-22 10-13z"];
  var N = NAMES.length, ADJ = NAMES.map(function () { return []; });
  ROADS.forEach(function (e) { ADJ[e[0]].push([e[1], e[2]]); ADJ[e[1]].push([e[0], e[2]]); });

  /* ---------- yollar ---------- */
  /* Dijkstra; fewest: önce yol sayısı, eşitlikte km. noNode ve noRoad, Yen'in kapattığı düğüm ve kenarlardır. */
  function search(a, b, opt) {
    opt = opt || {};
    var BIG = opt.fewest ? 100000 : 0, dist = NAMES.map(function () { return Infinity; }), prev = {}, done = {}, order = [], u, i;
    dist[a] = 0;
    for (;;) {
      u = -1;
      for (i = 0; i < N; i++) if (!done[i] && dist[i] < Infinity && (u < 0 || dist[i] < dist[u])) u = i;
      if (u < 0) break;
      done[u] = true; order.push(u);
      if (u === b) break;
      ADJ[u].forEach(function (e) {
        var v = e[0], d = dist[u] + e[1] + BIG;
        if (done[v] || (opt.noNode && opt.noNode[v]) || (opt.noRoad && opt.noRoad[u + "-" + v])) return;
        if (d < dist[v]) { dist[v] = d; prev[v] = u; }
      });
    }
    var path = null;
    if (b != null && done[b]) for (path = [b]; path[0] !== a;) path.unshift(prev[path[0]]);
    return { dist: dist, prev: prev, order: order, path: path };
  }
  function road(a, b) { for (var i = 0; i < ADJ[a].length; i++) if (ADJ[a][i][0] === b) return ADJ[a][i][1]; return Infinity; }
  function length(path) { for (var s = 0, i = 1; i < path.length; i++) s += road(path[i - 1], path[i]); return s; }
  /* Yen: uzunluk sırasına göre ilk k yol, hiçbir şehirden iki kez geçmez */
  function routes(a, b, k) {
    var out = [search(a, b).path], cand = [], seen = {};
    while (out.length < k) {
      var last = out[out.length - 1];
      for (var i = 0; i < last.length - 1; i++) {
        var head = last.slice(0, i + 1), noRoad = {}, noNode = {};
        out.forEach(function (p) { if (p.slice(0, i + 1).join() === head.join()) noRoad[p[i] + "-" + p[i + 1]] = true; });
        head.slice(0, -1).forEach(function (v) { noNode[v] = true; });
        var tail = search(last[i], b, { noNode: noNode, noRoad: noRoad }).path;
        if (!tail) continue;
        var p = head.slice(0, -1).concat(tail);
        if (!seen[p.join()]) { seen[p.join()] = true; cand.push(p); }
      }
      if (!cand.length) break;
      cand.sort(function (x, y) { return length(x) - length(y); });
      out.push(cand.shift());
    }
    return out;
  }

  /* ---------- gezinti ---------- */
  /* komşular yakından uzağa sıralı denenir; wait: o adımda kuyrukta (BFS) ya da yığında (DFS) duran şehirler */
  function walk(a, kind) {
    var out = { order: [], prev: {}, depth: {}, wait: [] }, seen = {}, near = ADJ.map(function (l) { return l.slice().sort(function (x, y) { return x[1] - y[1]; }).map(function (e) { return e[0]; }); });
    function visit(v, wait) { out.order.push(v); out.wait.push(wait); }
    seen[a] = true; out.depth[a] = 0;
    if (kind === "bfs") {
      for (var q = [a]; q.length;) {
        var u = q.shift();
        near[u].forEach(function (v) { if (!seen[v]) { seen[v] = true; out.prev[v] = u; out.depth[v] = out.depth[u] + 1; q.push(v); } });
        visit(u, q.slice());
      }
    } else (function dfs(u, path) {
      visit(u, path);
      near[u].forEach(function (v) { if (!seen[v]) { seen[v] = true; out.prev[v] = u; out.depth[v] = out.depth[u] + 1; dfs(v, path.concat(u)); } });
    })(a, []);
    out.max = Math.max.apply(null, out.order.map(function (v) { return out.depth[v]; }));
    return out;
  }

  /* ---------- tur ---------- */
  var ALL = NAMES.map(function (_, i) { return search(i); });
  function km(a, b) { return ALL[a].dist[b]; }
  function between(a, b) { for (var p = [b]; p[0] !== a;) p.unshift(ALL[a].prev[p[0]]); return p; }
  function tourKm(t) { for (var s = 0, i = 0; i < t.length; i++) s += km(t[i], t[(i + 1) % t.length]); return s; }
  function nearest(cities) {
    var left = cities.slice(1), t = [cities[0]];
    while (left.length) {
      var u = t[t.length - 1], b = 0;
      left.forEach(function (v, i) { if (km(u, v) < km(u, left[b])) b = i; });
      t.push(left.splice(b, 1)[0]);
    }
    return t;
  }
  /* 2-opt: her adımda en çok kısaltan iki bağlantıyı değiştirir; ara turların hepsini döndürür */
  function twoOpt(t) {
    var steps = [t.slice()], n = t.length;
    for (;;) {
      var best = 0, bi, bj;
      for (var i = 0; i < n - 1; i++) for (var j = i + 2; j < n; j++) {
        if (i === 0 && j === n - 1) continue;
        var a = t[i], b = t[i + 1], c = t[j], d = t[(j + 1) % n], g = km(a, b) + km(c, d) - km(a, c) - km(b, d);
        if (g > best) { best = g; bi = i; bj = j; }
      }
      if (!best) return steps;
      t = t.slice(0, bi + 1).concat(t.slice(bi + 1, bj + 1).reverse(), t.slice(bj + 1));
      steps.push(t);
    }
  }
  /* Held–Karp: 2^n · n² işlem; en çok LIMIT şehir */
  var LIMIT = 13;
  function exact(cities) {
    var n = cities.length - 1, F = 1 << n, d = cities.map(function (a) { return cities.map(function (b) { return km(a, b); }); });
    var cost = new Float64Array(F * n).fill(Infinity), from = new Int8Array(F * n), s, i, j, v;
    for (i = 0; i < n; i++) cost[(1 << i) * n + i] = d[0][i + 1];
    for (s = 1; s < F; s++) for (i = 0; i < n; i++) {
      var c = cost[s * n + i];
      if (c === Infinity) continue;
      for (j = 0; j < n; j++) {
        if (s >> j & 1) continue;
        v = (s | 1 << j) * n + j;
        if (c + d[i + 1][j + 1] < cost[v]) { cost[v] = c + d[i + 1][j + 1]; from[v] = i; }
      }
    }
    var end = 0, t = [];
    for (i = 1; i < n; i++) if (cost[(F - 1) * n + i] + d[i + 1][0] < cost[(F - 1) * n + end] + d[end + 1][0]) end = i;
    for (s = F - 1, i = end; s;) { t.unshift(cities[i + 1]); j = from[s * n + i]; s ^= 1 << i; i = j; }
    return [cities[0]].concat(t);
  }
  function startAt(t, c) { var i = t.indexOf(c); return t.slice(i).concat(t.slice(0, i)); }

  var CORE = { NAMES: NAMES, ROADS: ROADS, BEST: BEST, search: search, routes: routes, walk: walk, length: length, km: km, between: between, tourKm: tourKm, nearest: nearest, twoOpt: twoOpt, exact: exact, LIMIT: LIMIT };
  if (typeof module !== "undefined" && module.exports) { module.exports = CORE; return; }

  /* ---------- sayfa ---------- */
  var EN = (document.getElementById("ds-sim").getAttribute("lang") || "").indexOf("en") === 0;
  function num(x) { return String(x).replace(/\B(?=(\d{3})+$)/g, EN ? "," : "."); }
  function say(o, k) { return o[EN ? "en" : "tr"].replace(/\{(\w+)\}/g, function (_, w) { return k && k[w] != null ? k[w] : ""; }); }
  var T = {
    pick: { tr: "Haritada bir şehre dokun, yollarını gör. Yer bulamayan mesafeler yakınlaşınca görünür.", en: "Tap a city on the map to see its roads. Zoom in to see the distances that do not fit." },
    one: { tr: "{a}: {n} doğrudan yol. En yakını {b}, {k} km. Rota için ikinci bir şehre dokun.", en: "{a}: {n} direct roads. The nearest city is {b}, {k} km away. Tap a second city for a route." },
    first: { tr: "En kısa", en: "Shortest" }, nth: { tr: "{i}. en kısa", en: "{i}" }, few: { tr: "En az yol (BFS)", en: "Fewest roads (BFS)" },
    row: { tr: "{k} km · {n} yol", en: "{k} km · {n} {r}" },
    seen: { tr: "Dijkstra bitti: {b} şehrine gelene kadar {n} şehrin en kısa uzaklığı kesinleşti. {k} km.", en: "Dijkstra is done: it settled {n} cities before the route to {b} was certain. {k} km." },
    step: { tr: "{i}. şehir kesinleşti: {a}, {k} km", en: "City {i} settled: {a}, {k} km" },
    walkPick: { tr: "Başlangıç ilini seç ya da haritada dokun.", en: "Choose a starting city, or tap one on the map." },
    walkReady: { tr: "Gezinti {a} ilinden başlayacak. BFS ya da DFS'yi çalıştır.", en: "The traversal will start from {a}. Run BFS or DFS." },
    bfsStep: { tr: "{i}. {a} · {d}. düzey · kuyrukta {w} şehir", en: "{i}. {a} · level {d} · {w} in the queue" },
    dfsStep: { tr: "{i}. {a} · derinlik {d} · yığında {w} şehir", en: "{i}. {a} · depth {d} · {w} on the stack" },
    bfsDone: { tr: "BFS 81 şehri düzey düzey gezdi. {a} ilinden her şehre en çok {d} yolla gidilir; en son {b} gezildi.", en: "BFS visited all 81 cities level by level. No city is more than {d} roads from {a}. The last one visited was {b}." },
    dfsDone: { tr: "DFS 81 şehri gezdi. Gidebildiği yere kadar gidip geri döndü; en derin şehir {d} yol içeride, {b}.", en: "DFS visited all 81 cities. It kept going as far as it could, then turned back. The deepest city, {b}, is {d} roads down." },
    bfsRow: { tr: "{d} düzey", en: "{d} levels" }, dfsRow: { tr: "derinlik {d}", en: "depth {d}" },
    empty: { tr: "Uğranacak şehirlere dokun ya da rastgele seç.", en: "Tap the cities to visit, or pick some at random." },
    few3: { tr: "{n} şehir seçili. Tur için en az üç şehir gerekir.", en: "{n} selected. A tour needs at least three cities." },
    ready: { tr: "{n} şehir seçili, tur {a} şehrinden başlar. Bir yöntem seç.", en: "{n} cities selected, starting from {a}. Choose a method." },
    nn: { tr: "En yakın komşu", en: "Nearest neighbor" }, opt: { tr: "2-opt", en: "2-opt" }, ex: { tr: "En kısa tur", en: "Shortest tour" },
    toKm: { tr: "{k} km", en: "{k} km" }, more: { tr: "%{p} uzun", en: "{p}% longer" }, same: { tr: "en kısa", en: "shortest" },
    nnDone: { tr: "En yakın komşu: {k} km. Hızlı bir yöntem, ama son adımlarda uzun yollar kalır.", en: "Nearest neighbor: {k} km. It is fast, but long roads are left for the end." },
    optDone: { tr: "2-opt, {n} değişiklikle {a} km'lik turu {k} km'ye indirdi.", en: "2-opt cut the tour from {a} km to {k} km in {n} {s}." },
    optNone: { tr: "2-opt bu turda düzeltecek bir şey bulamadı: {k} km.", en: "2-opt found nothing to improve in this tour: {k} km." },
    exDone: { tr: "En kısa tur {k} km. Held–Karp yaklaşık {n} adımda buldu; bütün turları denemek {m} tur demekti.", en: "The shortest tour is {k} km. Held–Karp needed about {n} steps; trying every tour would mean {m} of them." },
    allDone: { tr: "81 ilin en kısa turu {k} km. Bu tur sayfada aranmadı, tam sayılı programlamayla önceden bulundu.", en: "The shortest tour of all 81 cities is {k} km. It was found beforehand with integer programming, not by this page." },
    big: { tr: "Kesin çözüm en çok {n} şehir için hesaplanır. {c} şehir seçili; bir yöntemle yaklaş ya da şehir çıkar.", en: "The exact method handles up to {n} cities and you have {c}. Use another method, or remove some." },
    run: { tr: "{k} km", en: "{k} km so far" }, stop: { tr: "Durdur", en: "Stop" }, map: { tr: "Türkiye haritası: 81 il merkezi ve aralarındaki yollar", en: "Map of Turkey: 81 provincial capitals and the roads between them" }
  };
  function $(id) { return document.getElementById("ds-yol-" + id); }
  var NS = "http://www.w3.org/2000/svg", calm = global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)");
  function el(tag, cls, par) { var e = document.createElementNS(NS, tag); if (cls) e.setAttribute("class", cls); if (par) par.appendChild(e); return e; }

  var svg = $("svg"), W = 2004, H = 854, view = { x: 0, y: 0, k: 1 }, timer = 0;
  var mode = "route", A = 27, B = 34, list = [], pickRow = 0, settled = null, cities = [], tours = {}, shown = null, root = 27, trees = {}, tree = null, upTo = 0;
  svg.setAttribute("aria-label", say(T.map));
  var gLand = el("g", "ds-yol__land", svg), gRoad = el("g", "ds-yol__roads", svg), gOn = el("g", "ds-yol__on", svg), gKm = el("g", "ds-yol__kms", svg), gDot = el("g", "ds-yol__dots", svg), gName = el("g", "ds-yol__names", svg);
  LAND.forEach(function (d) { el("path", "", gLand).setAttribute("d", d); });
  var lines = ROADS.map(function (e) {
    var l = el("line", "", gRoad), a = XY[e[0]], b = XY[e[1]], t;
    l.setAttribute("x1", a[0]); l.setAttribute("y1", a[1]); l.setAttribute("x2", b[0]); l.setAttribute("y2", b[1]);
    t = el("text", "", gKm); t.textContent = e[2];
    return { a: e[0], b: e[1], text: t, p: a, q: b, s: String(e[2]) };
  });
  var dots = NAMES.map(function (_, i) { var c = el("circle", "", gDot); c.setAttribute("cx", XY[i][0]); c.setAttribute("cy", XY[i][1]); return c; });
  var orders = NAMES.map(function (_, i) { var t = el("text", "ds-yol__order", gDot); t.setAttribute("x", XY[i][0]); return t; });
  /* şehir adının yeri: sekiz konumdan en az çakışanı */
  var SHORT = { "Afyonkarahisar": "Afyon", "Kahramanmaraş": "K. Maraş", "Gaziantep": "G. Antep" }, F0 = 25;
  var names = (function () {
    var placed = [], res = [], idx = NAMES.map(function (_, i) { return i; }).sort(function (p, q) { return ADJ[q].length - ADJ[p].length; });
    idx.forEach(function (i) {
      var s = SHORT[NAMES[i]] || NAMES[i], w = s.length * F0 * .54, x = XY[i][0], y = XY[i][1], best = null;
      [[0, -.62, 0], [0, 1.25, 0], [.5, .34, 1], [-.5, .34, -1], [.4, -.4, 1], [-.4, -.4, -1], [.4, 1, 1], [-.4, 1, -1]].forEach(function (o, r) {
        var x0 = x + o[0] * F0 + (o[2] - 1) * w / 2, y1 = y + o[1] * F0, box = [x0, y1 - F0 * .8, x0 + w, y1 + F0 * .15], c = r * 6;
        placed.forEach(function (b) { var ox = Math.min(b[2], box[2]) - Math.max(b[0], box[0]), oy = Math.min(b[3], box[3]) - Math.max(b[1], box[1]); if (ox > 0 && oy > 0) c += ox * oy; });
        XY.forEach(function (p, j) { if (j !== i && p[0] > box[0] - 6 && p[0] < box[2] + 6 && p[1] > box[1] - 6 && p[1] < box[3] + 6) c += 260; });
        if ((i === 46 || i === 26) && r !== 1) c += 9999;
        if (box[0] < 0 || box[2] > W || box[1] < 0 || box[3] > H) c += 900;
        if (!best || c < best.c) best = { c: c, o: o, box: box };
      });
      placed.push(best.box);
      var t = el("text", "", gName); t.textContent = s;
      t.setAttribute("text-anchor", ["end", "middle", "start"][best.o[2] + 1]);
      res[i] = { t: t, o: best.o, s: s };
    });
    return res;
  })();

  /* ---------- görünüm ---------- */
  function box() { var w = svg.clientWidth || 776, h = svg.clientHeight || 340, s = Math.min(w / W, h / H) * view.k; return { w: w / s, h: h / s, s: s }; }
  function place() {
    var b = box(), slack = 40;
    view.x = b.w >= W + slack ? (W - b.w) / 2 : Math.max(-slack / 2, Math.min(W + slack / 2 - b.w, view.x));
    view.y = b.h >= H + slack ? (H - b.h) / 2 : Math.max(-slack / 2, Math.min(H + slack / 2 - b.h, view.y));
    svg.setAttribute("viewBox", [view.x, view.y, b.w, b.h].map(function (v) { return v.toFixed(1); }).join(" "));
    /* yazılar yakınlaştıkça ekranda biraz büyür, haritaya göre küçülür */
    var f = Math.max(9.7, 9.9 * Math.pow(b.s / .388, .42)) / b.s, r = Math.max(3.4, 3.6 * Math.pow(b.s / .388, .4)) / b.s;
    svg.style.setProperty("--f", f.toFixed(1) + "px"); svg.style.setProperty("--u", (1 / b.s).toFixed(2) + "px");
    svg.classList.toggle("is-far", b.s < .33);
    labels(f, b.s);
    dots.forEach(function (d, i) {
      var c = d.getAttribute("class") || "", big = /is-stop/.test(c) && cities.length <= 25;
      d.setAttribute("r", (r * (big ? 2.1 : /is-(end|stop|via)/.test(c) ? 1.5 : 1)).toFixed(1));
      orders[i].setAttribute("y", (XY[i][1] + f * .36).toFixed(1));
    });
    $("out").disabled = view.k <= 1; $("in").disabled = view.k >= 6;
  }
  /* yazılar üst üste binmesin: önce yoldaki şehirler, sonra ötekiler, en son uzunluklar; yer bulamayan gizlenir, yakınlaşınca görünür */
  function labels(f, s) {
    var taken = [], far = s < .33;
    function free(x0, y1, w, h) {
      for (var i = 0, t; i < taken.length; i++) { t = taken[i]; if (x0 < t[2] && x0 + w > t[0] && y1 - h * .8 < t[3] && y1 + h * .2 > t[1]) return false; }
      return true;
    }
    function keep(x0, y1, w, h) { taken.push([x0, y1 - h * .8, x0 + w, y1 + h * .2]); }
    var on = function (e) { return (e.getAttribute("class") || "") !== ""; };
    [true, false].forEach(function (turn) {
      names.forEach(function (n, i) {
        if (on(n.t) !== turn) return;
        var w = n.s.length * f * .52, x = XY[i][0] + n.o[0] * f, y = XY[i][1] + n.o[1] * f, x0 = x + (n.o[2] - 1) * w / 2;
        n.t.setAttribute("x", x.toFixed(1)); n.t.setAttribute("y", y.toFixed(1));
        var ok = turn || (!far && free(x0 + f * .6, y, w - f * 1.2, f * .5));
        n.t.style.visibility = ok ? "" : "hidden";
        if (ok) keep(x0, y, w, f);
      });
    });
    var all = $("km").checked && !svg.classList.contains("is-focus") && !far;
    lines.slice().sort(function (a, b) { return on(b.text) - on(a.text); }).forEach(function (l) {
      var hot = on(l.text), h = hot ? f : f * .84, w = l.s.length * h * .58, len = Math.hypot(l.p[0] - l.q[0], l.p[1] - l.q[1]), put = false;
      if ((hot || all) && len > w + f * .9) [.5, .4, .6, .3, .7].forEach(function (k) {
        var x = l.p[0] + (l.q[0] - l.p[0]) * k, y = l.p[1] + (l.q[1] - l.p[1]) * k + h * .32;
        if (put || !free(x - w / 2, y, w, h)) return;
        put = true; keep(x - w / 2, y, w, h); l.text.setAttribute("x", x.toFixed(1)); l.text.setAttribute("y", y.toFixed(1));
      });
      l.text.style.visibility = put ? "" : "hidden";
    });
  }
  function zoom(q) {
    var b = box(), cx = view.x + b.w / 2, cy = view.y + b.h / 2;
    view.k = q ? Math.max(1, Math.min(6, view.k * q)) : 1;
    b = box(); view.x = cx - b.w / 2; view.y = cy - b.h / 2; place();
    svg.classList.toggle("is-zoomed", view.k > 1);
  }

  /* ---------- çizim ---------- */
  function trail(path, cls) { el("polyline", cls || "", gOn).setAttribute("points", path.map(function (v) { return XY[v].join(); }).join(" ")); }
  function paint() {
    var cls = NAMES.map(function () { return ""; }), hot = {}, on = {}, i, act = mode === "route" ? A != null : mode === "walk" ? !!tree : !!shown;
    function mark(p) { for (var k = 1; k < p.length; k++) hot[Math.max(p[k], p[k - 1]) + "-" + Math.min(p[k], p[k - 1])] = true; }
    gOn.textContent = "";
    if (mode === "route") {
      if (A != null && B == null) ADJ[A].forEach(function (e) { mark([A, e[0]]); trail([A, e[0]], "is-near"); cls[e[0]] = "is-via"; });
      if (settled) settled.forEach(function (v) { cls[v] = "is-done"; on[v] = v; });
      else if (B != null && list[pickRow]) { mark(list[pickRow].path); trail(list[pickRow].path); list[pickRow].path.forEach(function (v) { cls[v] = "is-via"; }); }
      if (A != null) cls[A] = "is-end"; if (B != null) cls[B] = "is-end";
    } else if (mode === "walk") {
      if (tree) {
        var o = tree.order.slice(0, upTo), last = o[o.length - 1];
        o.forEach(function (v) { if (tree.prev[v] != null) trail([tree.prev[v], v], "is-tree"); cls[v] = "is-done"; });
        if (upTo < N) {
          tree.wait[upTo - 1].forEach(function (v) { if (cls[v] === "") cls[v] = "is-wait"; });
          for (var way = [last]; way[0] !== root;) way.unshift(tree.prev[way[0]]);
          trail(way); cls[last] = "is-via";
        }
      }
      if (root != null) cls[root] = "is-end";
    } else {
      if (shown) for (i = 0; i < shown.length - (shown.open ? 1 : 0); i++) { var p = between(shown[i], shown[(i + 1) % shown.length]); mark(p); trail(p); }
      cities.forEach(function (v) { cls[v] = "is-stop"; });
      if (cities.length) cls[cities[0]] += " is-end";
    }
    dots.forEach(function (d, k) { d.setAttribute("class", cls[k]); names[k].t.setAttribute("class", cls[k]); if (cls[k] && cls[k] !== "is-done") gName.appendChild(names[k].t); orders[k].textContent = mode === "tour" && cities.length <= 25 && shown && shown.indexOf(k) >= 0 ? shown.indexOf(k) + 1 : ""; });
    lines.forEach(function (l) { l.text.setAttribute("class", hot[l.a + "-" + l.b] || hot[l.b + "-" + l.a] ? "is-on" : ""); });
    svg.setAttribute("class", "ds-yol__map" + (act ? " is-focus" : "") + (mode === "tour" && cities.length > 25 ? " is-many" : "") + (view.k > 1 ? " is-zoomed" : "") + ($("km").checked ? " has-km" : ""));
    place();
  }
  function status(s, quiet) { var p = $("status"); p.setAttribute("aria-live", quiet ? "off" : "polite"); p.textContent = s; }
  function rows(items) {
    var box = $("list"); box.textContent = "";
    items.forEach(function (r) {
      var b = document.createElement("button"), x = document.createElement("b"), y = document.createElement("span");
      b.type = "button"; b.className = "ds-yol__route"; b.setAttribute("aria-pressed", String(!!r.on)); x.textContent = r.name; y.textContent = r.text; b.appendChild(x); b.appendChild(y);
      b.addEventListener("click", function () { var i = items.indexOf(r); halt(); r.go(); var c = $("list").children[i]; if (c) c.focus({ preventScroll: true }); });
      box.appendChild(b);
    });
    box.hidden = !items.length;
  }
  function halt() { if (timer) { clearTimeout(timer); timer = 0; if (mode === "tour" && shown && shown.final) shown = shown.final; } settled = null; busy(null); }
  function busy(id) {
    ["watch", "bfs", "dfs", "nn", "opt", "ex"].forEach(function (k) { var b = $(k); if (!b.dataset.t) b.dataset.t = b.textContent; b.textContent = k === id ? say(T.stop) : b.dataset.t; b.classList.toggle("is-running", k === id); });
  }
  function play(id, n, ms, frame, end) {
    if (calm && calm.matches) { end(); return; }
    var i = 0; busy(id);
    (function next() { if (i >= n) { timer = 0; busy(null); end(); return; } frame(i++); timer = setTimeout(next, ms); })();
  }

  /* ---------- iki şehir arası ---------- */
  function route() {
    halt(); pickRow = 0; list = [];
    if (A != null && B != null) {
      list = routes(A, B, 3).map(function (p, i) { return { path: p, name: i ? say(T.nth, { i: EN ? ["", "Second shortest", "Third shortest"][i] : i + 1 }) : say(T.first) }; });
      list.push({ path: search(A, B, { fewest: true }).path, name: say(T.few) });
    }
    showRoute();
  }
  function showRoute() {
    $("from").value = A == null ? "" : A; $("to").value = B == null ? "" : B; $("watch").disabled = B == null;
    rows(list.map(function (r, i) {
      return { name: r.name, text: say(T.row, { k: num(length(r.path)), n: r.path.length - 1, r: r.path.length === 2 ? "road" : "roads" }), on: i === pickRow, go: function () { pickRow = i; showRoute(); } };
    }));
    paint();
    if (A == null) status(say(T.pick));
    else if (B == null) { var c = ADJ[A].slice().sort(function (x, y) { return x[1] - y[1]; })[0]; status(say(T.one, { a: NAMES[A], n: ADJ[A].length, b: NAMES[c[0]], k: c[1] })); }
    else status(list[pickRow].path.map(function (v) { return NAMES[v]; }).join(" → "));
  }
  function watch() {
    if (timer) { route(); return; }
    halt(); pickRow = 0; showRoute();
    var r = search(A, B), o = r.order;
    play("watch", o.length, Math.max(45, Math.min(260, 6000 / o.length)), function (i) {
      settled = o.slice(0, i + 1); paint();
      settled.forEach(function (v) { if (r.prev[v] != null) trail([r.prev[v], v], "is-tree"); });
      status(say(T.step, { i: i + 1, a: NAMES[o[i]], k: num(r.dist[o[i]]) }), true);
    }, function () { settled = null; paint(); status(say(T.seen, { n: o.length, b: NAMES[B], k: num(r.dist[B]) })); });
  }

  /* ---------- gezinti ---------- */
  function setRoot(v) { halt(); root = v; trees = {}; tree = null; showWalk(); }
  function deepest(t) { return t.order.filter(function (v) { return t.depth[v] === t.max; })[0]; }
  function walkRows() {
    rows(["bfs", "dfs"].filter(function (k) { return trees[k]; }).map(function (k) {
      return { name: k.toUpperCase(), text: say(T[k + "Row"], { d: trees[k].max }), on: tree === trees[k], go: function () { ended(k); } };
    }));
  }
  function ended(k) { var t = tree = trees[k]; upTo = N; walkRows(); paint(); status(say(T[k + "Done"], { a: NAMES[root], d: t.max, b: NAMES[k === "bfs" ? t.order[N - 1] : deepest(t)] })); }
  function showWalk() {
    $("root").value = root == null ? "" : root; $("bfs").disabled = $("dfs").disabled = root == null;
    walkRows(); paint(); status(root == null ? say(T.walkPick) : say(T.walkReady, { a: NAMES[root] }));
  }
  function travel(k) {
    var same = $(k).classList.contains("is-running"), t;
    if (timer) { halt(); if (same) { ended(k); return; } }
    t = tree = trees[k] = walk(root, k); upTo = 1; walkRows();
    play(k, N, 150, function (i) { upTo = i + 1; paint(); status(say(T[k + "Step"], { i: i + 1, a: NAMES[t.order[i]], d: t.depth[t.order[i]], w: t.wait[i].length }), true); }, function () { ended(k); });
  }

  /* ---------- tur ---------- */
  function setCities(c) { halt(); cities = c; tours = {}; shown = null; showTour(); }
  function toggle(v) { var i = cities.indexOf(v), c = cities.slice(); if (i < 0) c.push(v); else c.splice(i, 1); setCities(c); }
  function results() {
    var best = tours.ex && tourKm(tours.ex);
    rows(["nn", "opt", "ex"].filter(function (k) { return tours[k]; }).map(function (k) {
      var L = tourKm(tours[k]), p = best ? Math.round((L / best - 1) * 1000) / 10 : 0;
      return { name: say(T[k]), text: say(T.toKm, { k: num(L) }) + (best && k !== "ex" ? " · " + (L === best ? say(T.same) : say(T.more, { p: EN ? p : String(p).replace(".", ",") })) : ""), on: shown === tours[k], go: function () { shown = tours[k]; results(); paint(); status(say(T.toKm, { k: num(L) }) + ": " + (cities.length <= 25 ? shown.concat(shown[0]).map(function (v) { return NAMES[v]; }).join(" → ") : say(T[k]))); } };
    }));
  }
  function showTour() {
    var n = cities.length; results(); paint();
    ["nn", "opt", "ex"].forEach(function (k) { $(k).disabled = n < 3; }); $("clear").disabled = !n;
    status(!n ? say(T.empty) : n < 3 ? say(T.few3, { n: n }) : say(T.ready, { n: n, a: NAMES[cities[0]] }));
  }
  function finish(k, t, s) { tours[k] = t; shown = t; results(); paint(); status(s); }
  function run(k) {
    if (timer) { halt(); results(); paint(); if (shown) status(say(T.toKm, { k: num(tourKm(shown)) })); return; }
    var t, s, n = cities.length;
    if (k === "nn") {
      t = nearest(cities); tours.nn = t; delete tours.opt;
      play("nn", n, Math.max(45, Math.min(320, 4500 / n)), function (i) { shown = t.slice(0, i + 1); shown.open = true; shown.final = t; paint(); for (var a = 0, j = 1; j <= i; j++) a += km(t[j - 1], t[j]); status(say(T.run, { k: num(a) }), true); },
        function () { finish("nn", t, say(T.nnDone, { k: num(tourKm(t)) })); });
    } else if (k === "opt") {
      if (!tours.nn) tours.nn = nearest(cities);
      s = twoOpt(tours.opt || tours.nn); t = s[s.length - 1];
      var a = tourKm(s[0]), b = tourKm(t), c = s.length - 1; tours.opt = t;
      play("opt", c ? s.length : 0, Math.max(120, Math.min(700, 6000 / s.length)), function (i) { shown = s[i].slice(); shown.final = t; paint(); status(say(T.run, { k: num(tourKm(s[i])) }), true); },
        function () { finish("opt", t, c ? say(T.optDone, { n: c, a: num(a), k: num(b), s: c === 1 ? "change" : "changes" }) : say(T.optNone, { k: num(b) })); });
    } else if (n === N) finish("ex", startAt(BEST, cities[0]), say(T.allDone, { k: num(tourKm(BEST)) }));
    else if (n > LIMIT) status(say(T.big, { n: LIMIT, c: n }));
    else {
      t = exact(cities); for (var f = 1, i = 2; i < n; i++) f *= i;
      finish("ex", t, say(T.exDone, { k: num(tourKm(t)), n: num((n - 1) * (n - 1) * Math.pow(2, n - 1)), m: num(f / 2) }));
    }
  }

  /* ---------- olaylar ---------- */
  function setMode(m) {
    halt(); mode = m;
    [["route", "route-box"], ["walk", "walk-box"], ["tour", "tour-box"]].forEach(function (p) { $(p[1]).hidden = p[0] !== m; $("m-" + p[0]).setAttribute("aria-pressed", String(p[0] === m)); });
    if (m === "route") route(); else if (m === "tour") showTour(); else if (tree) ended(tree === trees.bfs ? "bfs" : "dfs"); else showWalk();
  }
  function tap(v) {
    if (mode === "tour") { toggle(v); return; }
    if (mode === "walk") { setRoot(v); return; }
    if (A == null || B != null) { A = v; B = null; } else if (v === A) A = null; else B = v;
    route();
  }
  function point(e) { var m = svg.getScreenCTM().inverse(); return [e.clientX * m.a + m.e, e.clientY * m.d + m.f, m.a]; }
  var drag = null;
  svg.addEventListener("pointerdown", function (e) { if (e.isPrimary && !e.button) drag = { x: e.clientX, y: e.clientY, vx: view.x, vy: view.y, u: point(e)[2], id: e.pointerId, moved: false }; });
  svg.addEventListener("pointermove", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.abs(dx) + Math.abs(dy) > 8) { drag.moved = true; try { svg.setPointerCapture(e.pointerId); } catch (x) { /* işaretçi bırakılmış */ } }
    if (drag.moved && view.k > 1) { view.x = drag.vx - dx * drag.u; view.y = drag.vy - dy * drag.u; place(); }
  });
  svg.addEventListener("pointercancel", function () { drag = null; });
  svg.addEventListener("pointerup", function (e) {
    var d = drag; drag = null;
    if (!d || d.moved) return;
    var p = point(e), v = 0, h = function (i) { return Math.pow(XY[i][0] - p[0], 2) + Math.pow(XY[i][1] - p[1], 2); };
    for (var i = 1; i < N; i++) if (h(i) < h(v)) v = i;
    if (Math.sqrt(h(v)) < 26 * p[2] || Math.sqrt(h(v)) < 45) tap(v);
  });
  var abc = NAMES.map(function (_, i) { return i; }).sort(function (p, q) { return NAMES[p].localeCompare(NAMES[q], "tr"); });
  ["from", "to", "root", "add"].forEach(function (id) { abc.forEach(function (i) { var o = document.createElement("option"); o.value = i; o.textContent = NAMES[i]; $(id).appendChild(o); }); });
  $("from").addEventListener("change", function () { A = this.value === "" ? null : +this.value; if (A === B || A == null) B = null; route(); });
  $("to").addEventListener("change", function () { B = this.value === "" || +this.value === A || A == null ? null : +this.value; route(); });
  $("swap").addEventListener("click", function () { if (B != null) { var t = A; A = B; B = t; route(); } });
  $("root").addEventListener("change", function () { setRoot(this.value === "" ? null : +this.value); });
  ["bfs", "dfs"].forEach(function (k) { $(k).addEventListener("click", function () { travel(k); }); });
  $("add").addEventListener("change", function () { if (this.value !== "") toggle(+this.value); this.value = ""; });
  $("watch").addEventListener("click", watch);
  ["nn", "opt", "ex"].forEach(function (k) { $(k).addEventListener("click", function () { run(k); }); });
  $("ten").addEventListener("click", function () { var p = abc.slice(), c = []; while (c.length < 10) c.push(p.splice(Math.floor(Math.random() * p.length), 1)[0]); setCities(c); });
  $("all").addEventListener("click", function () { var s = cities.length ? cities[0] : A == null ? 27 : A; setCities([s].concat(abc.filter(function (i) { return i !== s; }))); });
  $("clear").addEventListener("click", function () { setCities([]); });
  $("m-route").addEventListener("click", function () { setMode("route"); }); $("m-walk").addEventListener("click", function () { setMode("walk"); }); $("m-tour").addEventListener("click", function () { setMode("tour"); });
  $("km").addEventListener("change", paint);
  $("in").addEventListener("click", function () { zoom(1.6); }); $("out").addEventListener("click", function () { zoom(1 / 1.6); }); $("fit").addEventListener("click", function () { zoom(0); });
  if (global.ResizeObserver) new ResizeObserver(place).observe(svg);
  setMode("route");
})(typeof window !== "undefined" ? window : this);
