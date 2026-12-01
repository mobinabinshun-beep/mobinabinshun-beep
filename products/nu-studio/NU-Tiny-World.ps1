# N.U Tiny World 0.3 — native, offline, visual world builder
# Windows PowerShell 2.0 / .NET Framework 3.5+ target. Physical Windows validation is required.
param([string]$Mode = "Create",[string]$Language = $env:NU_STUDIO_LANGUAGE)
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$languageContextPath = Join-Path $base "modules\NU-LanguageContext.ps1"
if (-not (Test-Path -LiteralPath $languageContextPath)) { throw "N.U language context module is missing." }
. $languageContextPath
$script:Language = Get-NULanguage $Language
if (@("Create","Play") -notcontains $Mode) { $Mode = "Create" }

$script:L = @{
 en = @{title="N.U Tiny World";choose="Choose your world";meadow="Sunny meadow";island="Little island";sky="Cloud world";empty="Empty land";tree="Tree";star="Star";water="Water";house="House";bridge="Bridge";player="My character";erase="Eraser";new="New world";undo="Undo";clear="Clear";save="Save my game";open="Open a game";play="Try my game";back="Back to building";hintBuild="Pick an object, then click or drag it onto the world.";hintPlay="Use the arrow keys or the big arrows to move and collect every star.";placed="Your world is growing!";saved="Your game is safely saved.";opened="Welcome back! Your world is open.";collected="You found a star!";won="You did it! You found every star.";invalid="This project is not valid or is not supported.";saveError="Your game could not be saved.";newError="The new world could not be created.";defaultName="My First World";goal="Mission: collect the stars";cancel="Cancel";select="Choose";yes="Yes";no="No";question="Save your changes before starting another world?";auto="Your changes were saved in your N.U Projects folder."}
 zh = @{title="N.U 小小世界";choose="选择你的世界";meadow="阳光草地";island="小岛";sky="云朵世界";empty="空旷土地";tree="树";star="星星";water="水";house="房子";bridge="桥";player="我的角色";erase="橡皮擦";new="新世界";undo="撤销";clear="清空";save="保存我的游戏";open="打开游戏";play="试玩我的游戏";back="返回建造";hintBuild="选择一个物件，然后点击或拖动到世界中。";hintPlay="使用方向键或大箭头移动并收集所有星星。";placed="你的世界正在成长！";saved="你的游戏已安全保存。";opened="欢迎回来！世界已打开。";collected="你找到一颗星星！";won="太棒了！你找到了所有星星。";invalid="此项目无效或不受支持。";saveError="无法保存你的游戏。";newError="无法创建新世界。";defaultName="我的第一个世界";goal="任务：收集星星";cancel="取消";select="选择";yes="是";no="否";question="开始新世界前要保存更改吗？";auto="更改已保存到 N.U Projects 文件夹。"}
 hi = @{title="N.U छोटी दुनिया";choose="अपनी दुनिया चुनें";meadow="धूप वाला मैदान";island="छोटा द्वीप";sky="बादलों की दुनिया";empty="खाली ज़मीन";tree="पेड़";star="तारा";water="पानी";house="घर";bridge="पुल";player="मेरा पात्र";erase="मिटाएँ";new="नई दुनिया";undo="पूर्ववत";clear="साफ़ करें";save="मेरा गेम सहेजें";open="गेम खोलें";play="मेरा गेम आज़माएँ";back="बनाने पर लौटें";hintBuild="एक वस्तु चुनें, फिर दुनिया पर क्लिक करें या खींचें।";hintPlay="चलने और सभी तारे लेने के लिए तीर कुंजियाँ या बड़े तीर दबाएँ।";placed="आपकी दुनिया बढ़ रही है!";saved="आपका गेम सुरक्षित सहेजा गया।";opened="वापसी पर स्वागत है! दुनिया खुल गई।";collected="आपको एक तारा मिला!";won="शाबाश! आपने सभी तारे पा लिए।";invalid="यह प्रोजेक्ट मान्य नहीं है या समर्थित नहीं है।";saveError="आपका गेम सहेजा नहीं जा सका।";newError="नई दुनिया नहीं बन सकी।";defaultName="मेरी पहली दुनिया";goal="मिशन: तारे इकट्ठा करें";cancel="रद्द करें";select="चुनें";yes="हाँ";no="नहीं";question="नई दुनिया शुरू करने से पहले बदलाव सहेजें?";auto="आपके बदलाव N.U Projects फ़ोल्डर में सहेजे गए।"}
 es = @{title="N.U Mundo pequeño";choose="Elige tu mundo";meadow="Pradera soleada";island="Isla pequeña";sky="Mundo de nubes";empty="Tierra vacía";tree="Árbol";star="Estrella";water="Agua";house="Casa";bridge="Puente";player="Mi personaje";erase="Borrador";new="Mundo nuevo";undo="Deshacer";clear="Limpiar";save="Guardar mi juego";open="Abrir un juego";play="Probar mi juego";back="Volver a construir";hintBuild="Elige un objeto y haz clic o arrástralo al mundo.";hintPlay="Usa las flechas del teclado o los botones grandes para recoger todas las estrellas.";placed="¡Tu mundo está creciendo!";saved="Tu juego se ha guardado de forma segura.";opened="¡Qué bueno verte! Tu mundo está abierto.";collected="¡Encontraste una estrella!";won="¡Lo lograste! Encontraste todas las estrellas.";invalid="Este proyecto no es válido o no es compatible.";saveError="No se pudo guardar tu juego.";newError="No se pudo crear el mundo.";defaultName="Mi primer mundo";goal="Misión: recoge las estrellas";cancel="Cancelar";select="Elegir";yes="Sí";no="No";question="¿Guardar los cambios antes de empezar otro mundo?";auto="Tus cambios se guardaron en la carpeta N.U Projects."}
 pt = @{title="N.U Mundo pequeno";choose="Escolha seu mundo";meadow="Campo ensolarado";island="Ilha pequena";sky="Mundo das nuvens";empty="Terreno vazio";tree="Árvore";star="Estrela";water="Água";house="Casa";bridge="Ponte";player="Meu personagem";erase="Borracha";new="Novo mundo";undo="Desfazer";clear="Limpar";save="Salvar meu jogo";open="Abrir um jogo";play="Experimentar meu jogo";back="Voltar a criar";hintBuild="Escolha um objeto e clique ou arraste para o mundo.";hintPlay="Use as setas do teclado ou os botões grandes para pegar todas as estrelas.";placed="Seu mundo está crescendo!";saved="Seu jogo foi salvo com segurança.";opened="Que bom ter você de volta! Seu mundo está aberto.";collected="Você encontrou uma estrela!";won="Muito bem! Você encontrou todas as estrelas.";invalid="Este projeto não é válido ou não é compatível.";saveError="Não foi possível salvar seu jogo.";newError="Não foi possível criar o mundo.";defaultName="Meu primeiro mundo";goal="Missão: colete as estrelas";cancel="Cancelar";select="Escolher";yes="Sim";no="Não";question="Salvar suas alterações antes de começar outro mundo?";auto="Suas alterações foram salvas na pasta N.U Projects."}
 fr = @{title="N.U Petit monde";choose="Choisis ton monde";meadow="Prairie ensoleillée";island="Petite île";sky="Monde des nuages";empty="Terrain vide";tree="Arbre";star="Étoile";water="Eau";house="Maison";bridge="Pont";player="Mon personnage";erase="Gomme";new="Nouveau monde";undo="Annuler";clear="Effacer";save="Enregistrer mon jeu";open="Ouvrir un jeu";play="Essayer mon jeu";back="Retour à la création";hintBuild="Choisis un objet, puis clique ou fais-le glisser dans le monde.";hintPlay="Utilise les flèches du clavier ou les grands boutons pour ramasser toutes les étoiles.";placed="Ton monde grandit !";saved="Ton jeu est enregistré en sécurité.";opened="Content de te revoir ! Ton monde est ouvert.";collected="Tu as trouvé une étoile !";won="Bravo ! Tu as trouvé toutes les étoiles.";invalid="Ce projet n’est pas valide ou n’est pas pris en charge.";saveError="Impossible d’enregistrer ton jeu.";newError="Impossible de créer le monde.";defaultName="Mon premier monde";goal="Mission : ramasser les étoiles";cancel="Annuler";select="Choisir";yes="Oui";no="Non";question="Enregistrer tes changements avant de créer un autre monde ?";auto="Tes changements ont été enregistrés dans N.U Projects."}
 fa = @{title="دنیای کوچک N.U";choose="دنیای خودت را انتخاب کن";meadow="چمنزار آفتابی";island="جزیرهٔ کوچک";sky="دنیای ابرها";empty="زمین خالی";tree="درخت";star="ستاره";water="آب";house="خانه";bridge="پل";player="شخصیت من";erase="پاک‌کن";new="دنیای تازه";undo="برگرداندن";clear="پاک‌کردن";save="ذخیرهٔ بازی من";open="بازکردن بازی";play="امتحان بازی من";back="بازگشت به ساخت";hintBuild="یک وسیله انتخاب کن و روی دنیا کلیک کن یا آن را بکش.";hintPlay="با کلیدهای جهت‌نما یا پیکان‌های بزرگ حرکت کن و همهٔ ستاره‌ها را جمع کن.";placed="دنیای تو در حال بزرگ‌شدن است!";saved="بازی تو با خیال راحت ذخیره شد.";opened="خوش برگشتی! دنیای تو باز شد.";collected="یک ستاره پیدا کردی!";won="آفرین! همهٔ ستاره‌ها را پیدا کردی.";invalid="این پروژه معتبر نیست یا پشتیبانی نمی‌شود.";saveError="ذخیرهٔ بازی ممکن نشد.";newError="ساخت دنیای تازه ممکن نشد.";defaultName="اولین دنیای من";goal="ماموریت: ستاره‌ها را جمع کن";cancel="لغو";select="انتخاب";yes="بله";no="نه";question="پیش از ساخت دنیای تازه، تغییرات ذخیره شوند؟";auto="تغییرات تو در پوشهٔ N.U Projects ذخیره شدند."}
 ar = @{title="عالم N.U الصغير";choose="اختر عالمك";meadow="مرج مشمس";island="جزيرة صغيرة";sky="عالم السحب";empty="أرض فارغة";tree="شجرة";star="نجمة";water="ماء";house="منزل";bridge="جسر";player="شخصيتي";erase="ممحاة";new="عالم جديد";undo="تراجع";clear="مسح";save="احفظ لعبتي";open="افتح لعبة";play="جرّب لعبتي";back="العودة إلى البناء";hintBuild="اختر شيئاً ثم انقر أو اسحبه إلى العالم.";hintPlay="استخدم مفاتيح الأسهم أو الأزرار الكبيرة لجمع كل النجوم.";placed="عالمك يكبر!";saved="تم حفظ لعبتك بأمان.";opened="مرحباً بعودتك! تم فتح عالمك.";collected="وجدت نجمة!";won="أحسنت! وجدت كل النجوم.";invalid="هذا المشروع غير صالح أو غير مدعوم.";saveError="تعذر حفظ لعبتك.";newError="تعذر إنشاء عالم جديد.";defaultName="عالمي الأول";goal="المهمة: اجمع النجوم";cancel="إلغاء";select="اختيار";yes="نعم";no="لا";question="هل تريد حفظ التغييرات قبل بدء عالم آخر؟";auto="تم حفظ تغييراتك في مجلد N.U Projects."}
}
$script:L = $script:L[$script:Language]
$script:Cols=12; $script:Rows=8; $script:Cell=56
$script:World=New-Object 'string[,]' 12,8
$script:Tool="tree"; $script:Playing=$false; $script:Dragging=$false; $script:Dirty=$false
$script:PlayerX=1; $script:PlayerY=1; $script:ProjectPath=""; $script:Preset="meadow"
$script:History=New-Object System.Collections.ArrayList
$script:LastDragCell=""
function New-DefaultProjectPath {
 $folder=Join-Path ([Environment]::GetFolderPath("MyDocuments")) "N.U Projects"
 if(-not (Test-Path -LiteralPath $folder)){New-Item -ItemType Directory -Path $folder -Force|Out-Null}
 $candidate=Join-Path $folder ($script:L.defaultName+".nuworld")
 $index=2
 while(Test-Path -LiteralPath $candidate){$candidate=Join-Path $folder ($script:L.defaultName+" "+$index+".nuworld");$index++}
 return $candidate
}
function Save-History {
 $copy=New-Object 'string[,]' $script:Cols,$script:Rows
 for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$copy[$x,$y]=$script:World[$x,$y]}}
 [void]$script:History.Add(@{World=$copy;PlayerX=$script:PlayerX;PlayerY=$script:PlayerY})
 if($script:History.Count -gt 30){$script:History.RemoveAt(0)}
}
function Undo-World {
 if($script:History.Count -lt 1){return}
 $last=$script:History[$script:History.Count-1];$script:History.RemoveAt($script:History.Count-1)
 for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$script:World[$x,$y]=$last.World[$x,$y]}}
 $script:PlayerX=$last.PlayerX;$script:PlayerY=$last.PlayerY;$script:Dirty=$true;$canvas.Invalidate();$status.Text=$script:L.hintBuild
}
function Get-BaseKind($x,$y) {
 if($script:Preset -eq "sky"){return "sky"}
 if($script:Preset -eq "island" -and ($x -lt 2 -or $x -gt 9 -or $y -lt 1 -or $y -gt 6)){return "water"}
 return "grass"
}
function New-World($preset) {
 $script:Preset=$preset
 for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$script:World[$x,$y]="empty"}}
 $script:PlayerX=1;$script:PlayerY=1
 if($preset -eq "island"){$script:PlayerX=2;$script:PlayerY=2}
 if($preset -eq "meadow"){$script:World[3,2]="tree";$script:World[8,2]="star";$script:World[7,5]="water";$script:World[9,5]="star"}
 elseif($preset -eq "island"){$script:World[4,3]="house";$script:World[7,4]="star";$script:World[1,4]="bridge";$script:World[9,2]="star"}
 elseif($preset -eq "sky"){$script:World[3,3]="star";$script:World[8,2]="star";$script:World[5,5]="bridge"}
 $script:History.Clear();$script:Dirty=$true
}
function Draw-Star($g,$rect) {
 $points=New-Object 'System.Drawing.Point[]' 10
 $cx=$rect.X+$rect.Width/2;$cy=$rect.Y+$rect.Height/2
 for($i=0;$i -lt 10;$i++){
  $angle=(-[Math]::PI/2)+($i*[Math]::PI/5)
  if(($i%2)-eq 0){$radius=$rect.Width*0.39}else{$radius=$rect.Width*0.17}
  $points[$i]=New-Object System.Drawing.Point([int]($cx+[Math]::Cos($angle)*$radius),[int]($cy+[Math]::Sin($angle)*$radius))
 }
 $b=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255,214,65));$p=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(173,117,25),2)
 $g.FillPolygon($b,$points);$g.DrawPolygon($p,$points);$b.Dispose();$p.Dispose()
}
function Draw-WorldObject($g,$kind,$rect) {
 $x=$rect.X;$y=$rect.Y;$w=$rect.Width;$h=$rect.Height
 if($kind -eq "tree"){
  $trunk=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(130,78,43));$leaf1=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(44,139,74));$leaf2=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(76,174,88))
  $g.FillRectangle($trunk,[int]($x+$w*.42),[int]($y+$h*.52),[int]($w*.16),[int]($h*.35))
  $g.FillEllipse($leaf1,[int]($x+$w*.13),[int]($y+$h*.10),[int]($w*.52),[int]($h*.55))
  $g.FillEllipse($leaf2,[int]($x+$w*.36),[int]($y+$h*.06),[int]($w*.52),[int]($h*.58))
  $trunk.Dispose();$leaf1.Dispose();$leaf2.Dispose()
 } elseif($kind -eq "star"){Draw-Star $g $rect}
 elseif($kind -eq "water"){
  $b=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(65,164,218));$p=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(199,239,250),3)
  $g.FillRectangle($b,$rect);for($i=0;$i -lt 2;$i++){$yy=[int]($y+$h*(.35+.3*$i));$g.DrawArc($p,[int]($x+$w*.12),$yy,[int]($w*.72),[int]($h*.25),190,150)}
  $b.Dispose();$p.Dispose()
 } elseif($kind -eq "house"){
  $wall=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(246,219,161));$roof=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(190,79,64));$door=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(108,69,48));$glass=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(110,193,221))
  $g.FillRectangle($wall,[int]($x+$w*.18),[int]($y+$h*.38),[int]($w*.64),[int]($h*.48))
  $pts=New-Object 'System.Drawing.Point[]' 3;$pts[0]=New-Object System.Drawing.Point([int]($x+$w*.10),[int]($y+$h*.42));$pts[1]=New-Object System.Drawing.Point([int]($x+$w*.50),[int]($y+$h*.06));$pts[2]=New-Object System.Drawing.Point([int]($x+$w*.90),[int]($y+$h*.42));$g.FillPolygon($roof,$pts)
  $g.FillRectangle($door,[int]($x+$w*.43),[int]($y+$h*.60),[int]($w*.16),[int]($h*.26));$g.FillRectangle($glass,[int]($x+$w*.24),[int]($y+$h*.49),[int]($w*.13),[int]($h*.13));$g.FillRectangle($glass,[int]($x+$w*.64),[int]($y+$h*.49),[int]($w*.13),[int]($h*.13))
  $wall.Dispose();$roof.Dispose();$door.Dispose();$glass.Dispose()
 } elseif($kind -eq "bridge"){
  $water=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(65,164,218));$wood=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(160,105,58));$rail=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(101,65,41),3)
  $g.FillRectangle($water,$rect);$g.FillRectangle($wood,[int]($x+$w*.08),[int]($y+$h*.42),[int]($w*.84),[int]($h*.25));$g.DrawLine($rail,[int]($x+$w*.12),[int]($y+$h*.36),[int]($x+$w*.88),[int]($y+$h*.36));$g.DrawLine($rail,[int]($x+$w*.12),[int]($y+$h*.72),[int]($x+$w*.88),[int]($y+$h*.72))
  for($i=1;$i -lt 5;$i++){$g.DrawLine($rail,[int]($x+$w*(.08+.17*$i)),[int]($y+$h*.43),[int]($x+$w*(.08+.17*$i)),[int]($y+$h*.65))}
  $water.Dispose();$wood.Dispose();$rail.Dispose()
 }
}
function Draw-Player($g,$rect) {
 $skin=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(255,205,158));$shirt=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(69,133,204));$pants=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(48,63,89),4);$eye=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(40,47,59))
 $x=$rect.X;$y=$rect.Y;$w=$rect.Width;$h=$rect.Height
 $g.FillEllipse($skin,[int]($x+$w*.31),[int]($y+$h*.06),[int]($w*.38),[int]($h*.36))
 $g.FillEllipse($eye,[int]($x+$w*.42),[int]($y+$h*.20),3,3);$g.FillEllipse($eye,[int]($x+$w*.56),[int]($y+$h*.20),3,3)
 $g.FillRectangle($shirt,[int]($x+$w*.29),[int]($y+$h*.42),[int]($w*.42),[int]($h*.30))
 $g.DrawLine($pants,[int]($x+$w*.39),[int]($y+$h*.70),[int]($x+$w*.32),[int]($y+$h*.94));$g.DrawLine($pants,[int]($x+$w*.61),[int]($y+$h*.70),[int]($x+$w*.68),[int]($y+$h*.94))
 $g.DrawLine($pants,[int]($x+$w*.30),[int]($y+$h*.48),[int]($x+$w*.12),[int]($y+$h*.66));$g.DrawLine($pants,[int]($x+$w*.70),[int]($y+$h*.48),[int]($x+$w*.88),[int]($y+$h*.66))
 $skin.Dispose();$shirt.Dispose();$pants.Dispose();$eye.Dispose()
}
function Draw-Ground($g,$x,$y,$rect) {
 $kind=Get-BaseKind $x $y
 if($kind -eq "water"){$c=[System.Drawing.Color]::FromArgb(91,177,218)}
 elseif($kind -eq "sky"){$c=[System.Drawing.Color]::FromArgb(161,216,240)}
 else{$c=[System.Drawing.Color]::FromArgb(151,207,127)}
 $b=New-Object System.Drawing.SolidBrush($c);$g.FillRectangle($b,$rect);$b.Dispose()
 if($kind -eq "grass"){
  $flower=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(230,235,150))
  if((($x*3+$y*5)%11)-eq 0){$g.FillEllipse($flower,[int]($rect.X+$rect.Width*.72),[int]($rect.Y+$rect.Height*.72),4,4)}
  $flower.Dispose()
 } elseif($kind -eq "sky" -and (($x+$y)%9)-eq 0){
  $cloud=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(235,250,255));$g.FillEllipse($cloud,[int]($rect.X+5),[int]($rect.Y+10),22,10);$g.FillEllipse($cloud,[int]($rect.X+14),[int]($rect.Y+6),22,14);$cloud.Dispose()
 }
 $gridPen=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(45,76,108,76),1);$g.DrawRectangle($gridPen,$rect);$gridPen.Dispose()
}
function New-ToolImage($kind) {
 $bmp=New-Object System.Drawing.Bitmap(36,36);$g=[System.Drawing.Graphics]::FromImage($bmp);$g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $r=New-Object System.Drawing.Rectangle(1,1,34,34)
 if($kind -eq "player"){Draw-Player $g $r}
 elseif($kind -eq "erase"){$p=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(190,65,75),5);$g.DrawLine($p,8,8,28,28);$g.DrawLine($p,28,8,8,28);$p.Dispose()}
 else{Draw-WorldObject $g $kind $r}
 $g.Dispose();return $bmp
}
function New-PresetPreview($preset) {
 $bmp=New-Object System.Drawing.Bitmap(170,100);$g=[System.Drawing.Graphics]::FromImage($bmp);$g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 if($preset -eq "sky"){$g.Clear([System.Drawing.Color]::FromArgb(157,213,239))}
 elseif($preset -eq "island"){$g.Clear([System.Drawing.Color]::FromArgb(76,165,216));$b=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(151,207,127));$g.FillEllipse($b,35,22,100,66);$b.Dispose()}
 else{$g.Clear([System.Drawing.Color]::FromArgb(151,207,127))}
 if($preset -eq "meadow" -or $preset -eq "island"){Draw-WorldObject $g "tree" (New-Object System.Drawing.Rectangle(22,16,42,70));Draw-WorldObject $g "star" (New-Object System.Drawing.Rectangle(105,18,40,40))}
 if($preset -eq "sky") {Draw-WorldObject $g "star" (New-Object System.Drawing.Rectangle(108,20,36,36))}
 if($preset -eq "empty"){$g.DrawLine((New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(90,130,90),3)),15,80,155,80)}
 $g.Dispose();return $bmp
}
function Select-WorldPreset {
 $dlg=New-Object System.Windows.Forms.Form;$dlg.Text=$script:L.choose;$dlg.StartPosition="CenterScreen";$dlg.Size=New-Object System.Drawing.Size(820,330);$dlg.MinimumSize=New-Object System.Drawing.Size(760,300);$dlg.BackColor=[System.Drawing.Color]::FromArgb(239,247,250);$dlg.Font=New-Object System.Drawing.Font("Tahoma",10)
 if($script:Language -eq "fa" -or $script:Language -eq "ar"){$dlg.RightToLeft=[System.Windows.Forms.RightToLeft]::Yes;$dlg.RightToLeftLayout=$true}
 $panel=New-Object System.Windows.Forms.FlowLayoutPanel;$panel.Dock="Fill";$panel.Padding=New-Object System.Windows.Forms.Padding(12);$panel.WrapContents=$true;$dlg.Controls.Add($panel)
 $script:ChosenPreset=""
 $presets=@(@("meadow",$script:L.meadow),@("island",$script:L.island),@("sky",$script:L.sky),@("empty",$script:L.empty))
 foreach($item in $presets){
  $btn=New-Object System.Windows.Forms.Button;$btn.Width=180;$btn.Height=220;$btn.Text=$item[1];$btn.Tag=$item[0];$btn.Font=New-Object System.Drawing.Font("Tahoma",10,[System.Drawing.FontStyle]::Bold);$btn.BackColor=[System.Drawing.Color]::White;$btn.Image=New-PresetPreview $item[0];$btn.ImageAlign="TopCenter";$btn.TextImageRelation="ImageAboveText";$btn.Add_Click({$script:ChosenPreset=[string]$this.Tag;$dlg.DialogResult=[System.Windows.Forms.DialogResult]::OK;$dlg.Close()});[void]$panel.Controls.Add($btn)
 }
 if($dlg.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){$chosen=$script:ChosenPreset}else{$chosen=""}
 foreach($btn in $panel.Controls){if($btn.Image){$btn.Image.Dispose()}}
 $dlg.Dispose();return $chosen
}
function Place-Tool($x,$y) {
 if($x -lt 0 -or $x -ge $script:Cols -or $y -lt 0 -or $y -ge $script:Rows){return}
 if($script:Tool -eq "erase"){$script:World[$x,$y]="empty"}
 elseif($script:Tool -eq "player"){
  if(((Get-BaseKind $x $y) -eq "water" -and $script:World[$x,$y] -ne "bridge") -or @("tree","house","water") -contains $script:World[$x,$y]){return}
  $script:PlayerX=$x;$script:PlayerY=$y
 }
 else{
  if($x -eq $script:PlayerX -and $y -eq $script:PlayerY -and @("tree","house","water") -contains $script:Tool){return}
  $script:World[$x,$y]=$script:Tool
 }
 $script:Dirty=$true;$canvas.Invalidate()
}
function Move-Player($dx,$dy) {
 if(-not $script:Playing){return}
 $nx=$script:PlayerX+$dx;$ny=$script:PlayerY+$dy
 if($nx -lt 0 -or $nx -ge $script:Cols -or $ny -lt 0 -or $ny -ge $script:Rows){return}
 $kind=$script:World[$nx,$ny]
 if(@("tree","house","water") -contains $kind){return}
 if((Get-BaseKind $nx $ny) -eq "water" -and $kind -ne "bridge"){return}
 if($kind -eq "star"){$script:World[$nx,$ny]="empty";$status.Text=$script:L.collected;$script:Dirty=$true}
 $script:PlayerX=$nx;$script:PlayerY=$ny
 $remaining=0;for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){if($script:World[$x,$y] -eq "star"){$remaining++}}}
 if($remaining -eq 0){$status.Text=$script:L.won}
 $canvas.Invalidate()
}
function Save-WorldProject {
 if([string]::IsNullOrEmpty($script:ProjectPath)){$script:ProjectPath=New-DefaultProjectPath}
 $folder=Split-Path -Parent $script:ProjectPath
 if(-not (Test-Path -LiteralPath $folder)){New-Item -ItemType Directory -Path $folder -Force|Out-Null}
 $xml=New-Object Xml.XmlDocument;$root=$xml.CreateElement("NUWorld");$root.SetAttribute("schema","2");$root.SetAttribute("width",[string]$script:Cols);$root.SetAttribute("height",[string]$script:Rows);$root.SetAttribute("preset",$script:Preset);$xml.AppendChild($root)|Out-Null
 $objects=$xml.CreateElement("Objects");$root.AppendChild($objects)|Out-Null
 for($x=0;$x -lt $script:Cols;$x++){
  for($y=0;$y -lt $script:Rows;$y++){
   $cellKind = $script:World.GetValue($x,$y)
   if($cellKind -ne "empty"){
    $e=$xml.CreateElement("Object")
    $e.SetAttribute("x",[string]$x)
    $e.SetAttribute("y",[string]$y)
    $e.SetAttribute("kind",[string]$cellKind)
    [void]$objects.AppendChild($e)
   }
  }
 }
 $player=$xml.CreateElement("Player");$player.SetAttribute("x",[string]$script:PlayerX);$player.SetAttribute("y",[string]$script:PlayerY);$root.AppendChild($player)|Out-Null
 $temp=$script:ProjectPath+".tmp";$xml.Save($temp)
 if(Test-Path -LiteralPath $script:ProjectPath){
  $backup=$script:ProjectPath+".bak"
  try{[System.IO.File]::Replace($temp,$script:ProjectPath,$backup)}catch{Copy-Item -LiteralPath $script:ProjectPath -Destination $backup -Force;Move-Item -LiteralPath $temp -Destination $script:ProjectPath -Force}
 }else{[System.IO.File]::Move($temp,$script:ProjectPath)}
 $script:Dirty=$false;$status.Text=$script:L.saved
}
function Open-WorldProject {
 if($script:Dirty){try{Save-WorldProject}catch{[System.Windows.Forms.MessageBox]::Show($script:L.saveError,$script:L.title)|Out-Null;return}}
 $d=New-Object System.Windows.Forms.OpenFileDialog;$d.Filter="N.U World (*.nuworld;*.xml)|*.nuworld;*.xml";$d.Multiselect=$false
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){
  try{
   $fileInfo=Get-Item -LiteralPath $d.FileName;if($fileInfo.Length -gt 100000){throw "size"};$xml=New-Object Xml.XmlDocument;$xml.XmlResolver=$null;$xml.Load($d.FileName);$root=$xml.DocumentElement
   if($root.Name -ne "NUWorld"){throw "format"}
   $schema=$root.GetAttribute("schema")
   if(@("1","2") -notcontains $schema){throw "schema"}
   $tempWorld=New-Object 'string[,]' $script:Cols,$script:Rows
   for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$tempWorld[$x,$y]="empty"}}
   $preset=$root.GetAttribute("preset");if(@("meadow","island","sky","empty") -notcontains $preset){$preset="meadow"}
   if($schema -eq "1"){$nodes=$xml.SelectNodes("/NUWorld/Grid/Cell")}else{$nodes=$xml.SelectNodes("/NUWorld/Objects/Object")}
   $seen=@{}
   foreach($node in $nodes){
    if([string]::IsNullOrEmpty($node.GetAttribute("x")) -or [string]::IsNullOrEmpty($node.GetAttribute("y"))){throw "coordinates"};$x=[int]$node.GetAttribute("x");$y=[int]$node.GetAttribute("y");$kind=$node.GetAttribute("kind")
    if($x -lt 0 -or $x -ge $script:Cols -or $y -lt 0 -or $y -ge $script:Rows){throw "bounds"}
    if($schema -eq "1"){$allowed=@("tree","star","water")}else{$allowed=@("tree","star","water","house","bridge")}
    if($allowed -notcontains $kind){throw "kind"}
    $key=$x.ToString()+","+$y.ToString();if($seen.ContainsKey($key)){throw "duplicate"};$seen[$key]=$true
    $tempWorld[$x,$y]=$kind
   }
   $p=$xml.SelectSingleNode("/NUWorld/Player");$px=1;$py=1
   if($p){if([string]::IsNullOrEmpty($p.GetAttribute("x")) -or [string]::IsNullOrEmpty($p.GetAttribute("y"))){throw "player"};$px=[int]$p.GetAttribute("x");$py=[int]$p.GetAttribute("y")}
   if($px -lt 0 -or $px -ge $script:Cols -or $py -lt 0 -or $py -ge $script:Rows){throw "player"}
   $script:World=$tempWorld;$script:PlayerX=$px;$script:PlayerY=$py;$script:Preset=$preset;$script:ProjectPath=$d.FileName;$script:Dirty=$false;$script:History.Clear();$status.Text=$script:L.opened;$canvas.Invalidate()
  }catch{[System.Windows.Forms.MessageBox]::Show($script:L.invalid,$script:L.title)|Out-Null}
 }
 $d.Dispose()
}
function Set-PlayMode($value) {
 $script:Playing=$value
 $toolsPanel.Visible=(-not $value);foreach($actionButton in $script:BuildActionButtons){$actionButton.Visible=(-not $value)};$playButton.Visible=(-not $value);$backButton.Visible=$value
 $arrows.Visible=$value
 if($value){$status.Text=$script:L.hintPlay}else{$status.Text=$script:L.hintBuild}
 $canvas.Invalidate()
}
if($Mode -eq "Create"){$preset=Select-WorldPreset;if([string]::IsNullOrEmpty($preset)){exit 0};New-World $preset}
else{New-World "meadow";$script:World[3,2]="tree";$script:World[8,2]="star";$script:World[9,5]="star";$script:World[6,4]="water";$script:World[6,5]="bridge";$script:Playing=$true;$script:Dirty=$false}
$script:ProjectPath=New-DefaultProjectPath

$form=New-Object System.Windows.Forms.Form;$form.Text=$script:L.title;$form.StartPosition="CenterScreen";$form.Size=New-Object System.Drawing.Size(1000,690);$form.MinimumSize=New-Object System.Drawing.Size(820,560);$form.BackColor=[System.Drawing.Color]::FromArgb(235,245,248);$form.Font=New-Object System.Drawing.Font("Tahoma",9);$form.KeyPreview=$true
if($script:Language -eq "fa" -or $script:Language -eq "ar"){$form.RightToLeft=[System.Windows.Forms.RightToLeft]::Yes;$form.RightToLeftLayout=$true}
$iconPath=Join-Path $base "N.U-Studio.ico";if(Test-Path -LiteralPath $iconPath){try{$form.Icon=New-Object System.Drawing.Icon($iconPath)}catch{}}
$canvas=New-Object System.Windows.Forms.Panel;$canvas.Dock="Fill";$canvas.BackColor=[System.Drawing.Color]::FromArgb(166,218,237);$form.Controls.Add($canvas)
$bottom=New-Object System.Windows.Forms.FlowLayoutPanel;$bottom.Dock="Bottom";$bottom.Height=58;$bottom.WrapContents=$false;$bottom.Padding=New-Object System.Windows.Forms.Padding(10,6,10,6);$bottom.BackColor=[System.Drawing.Color]::FromArgb(222,238,244);$form.Controls.Add($bottom)
$status=New-Object System.Windows.Forms.Label;$status.AutoSize=$false;$status.Width=650;$status.Height=38;$status.TextAlign="MiddleLeft";$status.Text=$script:L.hintBuild;$status.Font=New-Object System.Drawing.Font("Tahoma",10,[System.Drawing.FontStyle]::Bold);$status.ForeColor=[System.Drawing.Color]::FromArgb(43,83,106);[void]$bottom.Controls.Add($status)
$arrows=New-Object System.Windows.Forms.FlowLayoutPanel;$arrows.Width=220;$arrows.Height=42;$arrows.WrapContents=$false;$arrows.Visible=$false;[void]$bottom.Controls.Add($arrows)
function Add-Arrow($caption,$dx,$dy){$b=New-Object System.Windows.Forms.Button;$b.Text=$caption;$b.Width=42;$b.Height=38;$b.Font=New-Object System.Drawing.Font("Tahoma",14,[System.Drawing.FontStyle]::Bold);$b.Tag=@($dx,$dy);$b.Add_Click({Move-Player ([int]$this.Tag[0]) ([int]$this.Tag[1])});[void]$arrows.Controls.Add($b)}
Add-Arrow "←" -1 0;Add-Arrow "↑" 0 -1;Add-Arrow "↓" 0 1;Add-Arrow "→" 1 0
$top=New-Object System.Windows.Forms.FlowLayoutPanel;$top.Dock="Top";$top.Height=122;$top.WrapContents=$true;$top.Padding=New-Object System.Windows.Forms.Padding(8,5,8,5);$top.BackColor=[System.Drawing.Color]::FromArgb(222,238,244);$form.Controls.Add($top)
$toolsPanel=New-Object System.Windows.Forms.FlowLayoutPanel;$toolsPanel.AutoSize=$true;$toolsPanel.WrapContents=$false;$toolsPanel.Margin=New-Object System.Windows.Forms.Padding(0);[void]$top.Controls.Add($toolsPanel)
function Add-ToolButton($kind,$label) {
 $b=New-Object System.Windows.Forms.Button;$b.Text=$label;$b.Width=105;$b.Height=50;$b.Tag=$kind;$b.Image=New-ToolImage $kind;$b.ImageAlign="MiddleLeft";$b.TextImageRelation="ImageBeforeText";$b.Font=New-Object System.Drawing.Font("Tahoma",9,[System.Drawing.FontStyle]::Bold);$b.BackColor=[System.Drawing.Color]::White;$b.Margin=New-Object System.Windows.Forms.Padding(3);$b.Add_Click({$script:Tool=[string]$this.Tag;$status.Text=$script:L.hintBuild});[void]$toolsPanel.Controls.Add($b)
}
Add-ToolButton "tree" $script:L.tree;Add-ToolButton "star" $script:L.star;Add-ToolButton "water" $script:L.water;Add-ToolButton "house" $script:L.house;Add-ToolButton "bridge" $script:L.bridge;Add-ToolButton "player" $script:L.player;Add-ToolButton "erase" $script:L.erase
function Add-Action($label,$action,$width=100,$modeControl=$false){$b=New-Object System.Windows.Forms.Button;$b.Text=$label;$b.Width=$width;$b.Height=50;$b.Margin=New-Object System.Windows.Forms.Padding(3);$b.Font=New-Object System.Drawing.Font("Tahoma",9,[System.Drawing.FontStyle]::Bold);$b.BackColor=[System.Drawing.Color]::FromArgb(250,253,254);$b.Add_Click($action);[void]$top.Controls.Add($b);if(-not $modeControl){$script:BuildActionButtons += $b};return $b}
$script:BuildActionButtons=@()
[void](Add-Action $script:L.new {if($script:Dirty){try{Save-WorldProject}catch{[System.Windows.Forms.MessageBox]::Show($script:L.saveError,$script:L.title)|Out-Null;return}};$p=Select-WorldPreset;if(-not [string]::IsNullOrEmpty($p)){New-World $p;$script:ProjectPath=New-DefaultProjectPath;$canvas.Invalidate()}} 95)
[void](Add-Action $script:L.undo {Undo-World} 90)
[void](Add-Action $script:L.clear {Save-History;for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$script:World[$x,$y]="empty"}};$script:Dirty=$true;$canvas.Invalidate()} 90)
[void](Add-Action $script:L.save {try{Save-WorldProject}catch{[System.Windows.Forms.MessageBox]::Show($script:L.saveError,$script:L.title)|Out-Null}} 120)
[void](Add-Action $script:L.open {Open-WorldProject} 110)
$playButton=Add-Action $script:L.play {Set-PlayMode $true} 110 $true
$backButton=Add-Action $script:L.back {Set-PlayMode $false} 120 $true
$backButton.Visible=$script:Playing;$playButton.Visible=(-not $script:Playing)
$canvas.Add_Paint({
 $g=$_.Graphics;$g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $offsetX=[int](($canvas.ClientSize.Width-($script:Cols*$script:Cell))/2);$offsetY=[int](($canvas.ClientSize.Height-($script:Rows*$script:Cell))/2)
 for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){
  $r=New-Object System.Drawing.Rectangle(($offsetX+$x*$script:Cell),($offsetY+$y*$script:Cell),$script:Cell,$script:Cell)
  Draw-Ground $g $x $y $r
  $kind=$script:World[$x,$y];if($kind -ne "empty"){Draw-WorldObject $g $kind $r}
 }}
 $playerRect=New-Object System.Drawing.Rectangle(($offsetX+$script:PlayerX*$script:Cell+7),($offsetY+$script:PlayerY*$script:Cell+5),($script:Cell-14),($script:Cell-10))
 Draw-Player $g $playerRect
})
$canvas.Add_MouseDown({
 if($script:Playing){return}
 if($_.Button -ne [System.Windows.Forms.MouseButtons]::Left){return}
 $offsetX=[int](($canvas.ClientSize.Width-($script:Cols*$script:Cell))/2);$offsetY=[int](($canvas.ClientSize.Height-($script:Rows*$script:Cell))/2)
 $x=[int](($_.X-$offsetX)/$script:Cell);$y=[int](($_.Y-$offsetY)/$script:Cell)
 if($x -ge 0 -and $x -lt $script:Cols -and $y -ge 0 -and $y -lt $script:Rows){Save-History;$script:Dragging=$true;$script:LastDragCell=$x.ToString()+","+$y.ToString();Place-Tool $x $y;$status.Text=$script:L.placed}
})
$canvas.Add_MouseMove({
 if(-not $script:Dragging -or $script:Playing){return}
 if([System.Windows.Forms.Control]::MouseButtons -ne [System.Windows.Forms.MouseButtons]::Left){$script:Dragging=$false;return}
 $offsetX=[int](($canvas.ClientSize.Width-($script:Cols*$script:Cell))/2);$offsetY=[int](($canvas.ClientSize.Height-($script:Rows*$script:Cell))/2)
 $x=[int](($_.X-$offsetX)/$script:Cell);$y=[int](($_.Y-$offsetY)/$script:Cell);$key=$x.ToString()+","+$y.ToString()
 if($x -ge 0 -and $x -lt $script:Cols -and $y -ge 0 -and $y -lt $script:Rows -and $key -ne $script:LastDragCell){$script:LastDragCell=$key;Place-Tool $x $y}
})
$canvas.Add_MouseUp({$script:Dragging=$false;$script:LastDragCell=""})
$form.Add_KeyDown({
 if(-not $script:Playing){return}
 if($_.KeyCode -eq [System.Windows.Forms.Keys]::Left){Move-Player -1 0}
 elseif($_.KeyCode -eq [System.Windows.Forms.Keys]::Right){Move-Player 1 0}
 elseif($_.KeyCode -eq [System.Windows.Forms.Keys]::Up){Move-Player 0 -1}
 elseif($_.KeyCode -eq [System.Windows.Forms.Keys]::Down){Move-Player 0 1}
})
$form.Add_FormClosing({
 if($script:Dirty){try{Save-WorldProject}catch{[System.Windows.Forms.MessageBox]::Show($script:L.saveError,$script:L.title)|Out-Null}}
})
if($script:Playing){Set-PlayMode $true}else{Set-PlayMode $false}
[void]$form.ShowDialog()
foreach($control in $toolsPanel.Controls){if($control.Image){$control.Image.Dispose()}}
