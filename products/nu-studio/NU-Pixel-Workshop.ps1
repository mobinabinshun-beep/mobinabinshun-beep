# N.U Pixel Workshop 0.2 - offline pixel-art creator
# Windows PowerShell 2.0 / .NET Framework 3.5+ target; validate on real Windows 7 x86/x64.
param([string]$Language = $env:NU_STUDIO_LANGUAGE)
$ErrorActionPreference = "Stop"
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$languageContextPath = Join-Path $base "modules\NU-LanguageContext.ps1"
if (-not (Test-Path -LiteralPath $languageContextPath)) { throw "N.U language context module is missing." }
. $languageContextPath
$script:Language = Get-NULanguage $Language
$script:Words = @{
 en = @{title="N.U | Pixel Workshop";header="Create your world | Choose a color and paint";status="16×16 canvas • Start with a stencil, then make it yours";stencil="Starter opened. Change any color or pixel.";selected="Selected color: ";saved="Your artwork is saved.";opened="Your artwork is open.";invalid="This project file is not valid.";png="PNG image exported.";roleLabel="Character role";roles=@("Player","NPC","Companion","Enemy","Neutral");hero="Character starter";tree="Tree";rock="Rock";clear="Clear canvas";save="Save";open="Open";export="Export PNG";colors=@("Eraser","Charcoal","White","Red","Orange","Yellow","Green","Blue","Purple","Brown","Pink")}
 zh = @{title="N.U | 像素工作室";header="创造你的世界 | 选择颜色并绘画";status="16×16 画布 • 从模板开始，创造自己的作品";stencil="模板已打开。你可以修改任何颜色和像素。";selected="已选择颜色：";saved="作品已保存。";opened="作品已打开。";invalid="项目文件无效。";png="PNG 图片已导出。";roleLabel="角色类型";roles=@("玩家","非玩家角色","伙伴","敌人","中立");hero="角色模板";tree="树";rock="石头";clear="清空画布";save="保存";open="打开";export="导出 PNG";colors=@("橡皮擦","炭黑","白色","红色","橙色","黄色","绿色","蓝色","紫色","棕色","粉色")}
 hi = @{title="N.U | पिक्सेल कार्यशाला";header="अपनी दुनिया बनाएँ | रंग चुनें और चित्र बनाएँ";status="16×16 कैनवास • नमूने से शुरू करें और इसे अपना बनाएँ";stencil="नमूना खुल गया। रंग और पिक्सेल बदलें।";selected="चुना गया रंग: ";saved="आपकी कलाकृति सहेजी गई।";opened="आपकी कलाकृति खुल गई।";invalid="यह प्रोजेक्ट फ़ाइल मान्य नहीं है।";png="PNG चित्र निर्यात किया गया।";roleLabel="पात्र की भूमिका";roles=@("खिलाड़ी","NPC","साथी","शत्रु","तटस्थ");hero="पात्र नमूना";tree="पेड़";rock="पत्थर";clear="कैनवास साफ़ करें";save="सहेजें";open="खोलें";export="PNG निर्यात";colors=@("मिटाएँ","कोयला","सफ़ेद","लाल","नारंगी","पीला","हरा","नीला","बैंगनी","भूरा","गुलाबी")}
 es = @{title="N.U | Taller de píxeles";header="Crea tu mundo | Elige un color y dibuja";status="Lienzo 16×16 • Empieza con una plantilla y hazla tuya";stencil="Plantilla abierta. Cambia cualquier color o píxel.";selected="Color seleccionado: ";saved="Tu dibujo se ha guardado.";opened="Tu dibujo está abierto.";invalid="El archivo del proyecto no es válido.";png="Imagen PNG exportada.";roleLabel="Rol del personaje";roles=@("Jugador","NPC","Compañero","Enemigo","Neutral");hero="Plantilla de personaje";tree="Árbol";rock="Roca";clear="Limpiar lienzo";save="Guardar";open="Abrir";export="Exportar PNG";colors=@("Borrador","Carbón","Blanco","Rojo","Naranja","Amarillo","Verde","Azul","Morado","Marrón","Rosa")}
 pt = @{title="N.U | Oficina de pixels";header="Crie seu mundo | Escolha uma cor e desenhe";status="Tela 16×16 • Comece com um modelo e personalize";stencil="Modelo aberto. Altere qualquer cor ou pixel.";selected="Cor selecionada: ";saved="Sua arte foi salva.";opened="Sua arte está aberta.";invalid="Este arquivo de projeto não é válido.";png="Imagem PNG exportada.";roleLabel="Papel do personagem";roles=@("Jogador","NPC","Companheiro","Inimigo","Neutro");hero="Modelo de personagem";tree="Árvore";rock="Rocha";clear="Limpar tela";save="Salvar";open="Abrir";export="Exportar PNG";colors=@("Borracha","Carvão","Branco","Vermelho","Laranja","Amarelo","Verde","Azul","Roxo","Marrom","Rosa")}
 fr = @{title="N.U | Atelier pixel";header="Crée ton monde | Choisis une couleur et dessine";status="Toile 16×16 • Commence avec un modèle et personnalise-le";stencil="Modèle ouvert. Modifie les couleurs et les pixels.";selected="Couleur choisie : ";saved="Ton dessin est enregistré.";opened="Ton dessin est ouvert.";invalid="Ce fichier de projet n’est pas valide.";png="Image PNG exportée.";roleLabel="Rôle du personnage";roles=@("Joueur","PNJ","Compagnon","Ennemi","Neutre");hero="Modèle de personnage";tree="Arbre";rock="Roche";clear="Effacer la toile";save="Enregistrer";open="Ouvrir";export="Exporter PNG";colors=@("Gomme","Charbon","Blanc","Rouge","Orange","Jaune","Vert","Bleu","Violet","Marron","Rose")}
 fa = @{title="N.U | کارگاه پیکسل";header="دنیای خودت را بساز | رنگی بردار و نقاشی کن";status="بوم ۱۶×۱۶ • از یک شابلون شروع کن و آن را تغییر بده";stencil="شابلون باز شد؛ هر رنگ و پیکسلی را تغییر بده.";selected="رنگ انتخاب‌شده: ";saved="طرح تو ذخیره شد.";opened="طرح تو باز شد.";invalid="این فایل پروژه معتبر نیست.";png="تصویر PNG خروجی گرفته شد.";roleLabel="نقش شخصیت";roles=@("بازیکن","شخصیت غیرقابل‌بازی","همراه","دشمن","خنثی");hero="شابلون شخصیت";tree="درخت";rock="سنگ";clear="پاک‌کردن بوم";save="ذخیره";open="بازکردن";export="خروجی PNG";colors=@("پاک‌کن","ذغالی","سفید","قرمز","نارنجی","زرد","سبز","آبی","بنفش","قهوه‌ای","صورتی")}
 ar = @{title="N.U | ورشة البكسل";header="اصنع عالمك | اختر لوناً وارسم";status="لوحة 16×16 • ابدأ بقالب ثم أضف لمستك";stencil="تم فتح القالب. يمكنك تغيير الألوان والبكسلات.";selected="اللون المحدد: ";saved="تم حفظ عملك.";opened="تم فتح عملك.";invalid="ملف المشروع غير صالح.";png="تم تصدير صورة PNG.";roleLabel="دور الشخصية";roles=@("اللاعب","شخصية غير لاعبة","رفيق","عدو","محايد");hero="قالب شخصية";tree="شجرة";rock="صخرة";clear="مسح اللوحة";save="حفظ";open="فتح";export="تصدير PNG";colors=@("ممحاة","فحمي","أبيض","أحمر","برتقالي","أصفر","أخضر","أزرق","بنفسجي","بني","وردي")}
}
$script:Words = $script:Words[$script:Language]
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()

$script:W=16; $script:H=16; $script:Cell=24
$script:Pixels=New-Object 'int[,]' 16,16
$script:Palette=@(
 [System.Drawing.Color]::FromArgb(0,0,0,0),
 [System.Drawing.Color]::FromArgb(35,42,58),
 [System.Drawing.Color]::FromArgb(245,245,235),
 [System.Drawing.Color]::FromArgb(239,92,92),
 [System.Drawing.Color]::FromArgb(244,170,65),
 [System.Drawing.Color]::FromArgb(247,220,90),
 [System.Drawing.Color]::FromArgb(100,190,115),
 [System.Drawing.Color]::FromArgb(65,150,210),
 [System.Drawing.Color]::FromArgb(145,105,190),
 [System.Drawing.Color]::FromArgb(135,91,65),
 [System.Drawing.Color]::FromArgb(240,170,190)
)
$script:Names=$script:Words.colors
$script:Selected=6; $script:Project=""; $script:CharacterRole="Player"; $script:RoleCodes=@("Player","NPC","Companion","Enemy","Neutral")
$form=New-Object System.Windows.Forms.Form
$form.Text=$script:Words.title
$form.StartPosition="CenterScreen";$form.Size=New-Object System.Drawing.Size(850,650);$form.MinimumSize=New-Object System.Drawing.Size(760,590)
$form.BackColor=[System.Drawing.Color]::FromArgb(241,246,250);$form.Font=New-Object System.Drawing.Font("Tahoma",9);if($script:Language -eq "fa" -or $script:Language -eq "ar"){$form.RightToLeft=[System.Windows.Forms.RightToLeft]::Yes;$form.RightToLeftLayout=$true}
$header=New-Object System.Windows.Forms.Label;$header.Dock="Top";$header.Height=48;$header.Text="✦  "+$script:Words.header;$header.TextAlign="MiddleCenter";$header.Font=New-Object System.Drawing.Font("Tahoma",13,[System.Drawing.FontStyle]::Bold);$header.ForeColor=[System.Drawing.Color]::FromArgb(42,72,100);$form.Controls.Add($header)
$tools=New-Object System.Windows.Forms.FlowLayoutPanel;$tools.Dock="Top";$tools.Height=92;$tools.WrapContents=$true;$tools.BackColor=[System.Drawing.Color]::FromArgb(224,237,245);$form.Controls.Add($tools)
$canvas=New-Object System.Windows.Forms.Panel;$canvas.Dock="Fill";$canvas.BackColor=[System.Drawing.Color]::White;$canvas.Margin=New-Object System.Windows.Forms.Padding(12);$form.Controls.Add($canvas)
$status=New-Object System.Windows.Forms.Label;$status.Dock="Bottom";$status.Height=32;$status.Text=$script:Words.status;$status.TextAlign="MiddleCenter";$status.ForeColor=[System.Drawing.Color]::FromArgb(45,90,110);$form.Controls.Add($status)

function New-Tool($label,$action,$width){
 $b=New-Object System.Windows.Forms.Button;$b.Text=$label;$b.Width=$width;$b.Height=36;$b.Margin=New-Object System.Windows.Forms.Padding(5);$b.FlatStyle="Flat";$b.BackColor=[System.Drawing.Color]::White;$b.ForeColor=[System.Drawing.Color]::FromArgb(35,65,90);$b.Font=New-Object System.Drawing.Font("Tahoma",9,[System.Drawing.FontStyle]::Bold);$b.Add_Click($action);[void]$tools.Controls.Add($b);return $b
}
function Set-Pixel($x,$y,$value){if($x -ge 0 -and $x -lt $script:W -and $y -ge 0 -and $y -lt $script:H){$script:Pixels[$x,$y]=$value;$canvas.Invalidate()}}
function Apply-Stencil($kind){
 for($x=0;$x -lt $script:W;$x++){for($y=0;$y -lt $script:H;$y++){$script:Pixels[$x,$y]=0}}
 if($kind -eq "hero"){
  for($x=5;$x -le 10;$x++){for($y=2;$y -le 4;$y++){$script:Pixels[$x,$y]=4}}
  for($x=6;$x -le 9;$x++){for($y=5;$y -le 9;$y++){$script:Pixels[$x,$y]=2}}
  $script:Pixels[7,7]=1;$script:Pixels[9,7]=1
  for($x=5;$x -le 10;$x++){$script:Pixels[$x,10]=3}
  $script:Pixels[6,11]=1;$script:Pixels[9,11]=1
 } elseif($kind -eq "tree"){
  for($x=6;$x -le 9;$x++){for($y=8;$y -le 14;$y++){$script:Pixels[$x,$y]=9}}
  for($x=4;$x -le 11;$x++){for($y=4;$y -le 9;$y++){$script:Pixels[$x,$y]=6}}
  for($x=6;$x -le 9;$x++){for($y=2;$y -le 6;$y++){$script:Pixels[$x,$y]=6}}
  $script:Pixels[5,5]=5;$script:Pixels[10,7]=5
 } elseif($kind -eq "rock"){
  for($x=4;$x -le 11;$x++){for($y=7;$y -le 12;$y++){$script:Pixels[$x,$y]=8}}
  for($x=6;$x -le 9;$x++){for($y=5;$y -le 8;$y++){$script:Pixels[$x,$y]=8}}
  $script:Pixels[6,7]=2;$script:Pixels[7,6]=2;$script:Pixels[9,9]=1
 }
 $canvas.Invalidate();$status.Text=$script:Words.stencil
}
$roleLabel=New-Object System.Windows.Forms.Label;$roleLabel.Text=$script:Words.roleLabel;$roleLabel.AutoSize=$true;$roleLabel.Margin=New-Object System.Windows.Forms.Padding(8,10,3,3);[void]$tools.Controls.Add($roleLabel)
$roleBox=New-Object System.Windows.Forms.ComboBox;$roleBox.DropDownStyle="DropDownList";$roleBox.Width=190;$roleBox.Height=30
[void]$roleBox.Items.AddRange([object[]]$script:Words.roles);$roleBox.SelectedIndex=0
$roleBox.Add_SelectedIndexChanged({if($roleBox.SelectedIndex -ge 0){$script:CharacterRole=$script:RoleCodes[$roleBox.SelectedIndex]}})
[void]$tools.Controls.Add($roleBox)
$colorPanel=New-Object System.Windows.Forms.FlowLayoutPanel;$colorPanel.AutoSize=$true;$colorPanel.WrapContents=$false;$colorPanel.Margin=New-Object System.Windows.Forms.Padding(4);[void]$tools.Controls.Add($colorPanel)
for($i=0;$i -lt $script:Palette.Count;$i++){
 $idx=$i;$sw=New-Object System.Windows.Forms.Button;$sw.Width=34;$sw.Height=34;$sw.Margin=New-Object System.Windows.Forms.Padding(3);$sw.FlatStyle="Flat"
 if($i -eq 0){$sw.Text="×";$sw.BackColor=[System.Drawing.Color]::White}else{$sw.BackColor=$script:Palette[$i]}
 $sw.Tag=$idx;$sw.Add_Click({$script:Selected=[int]$this.Tag;$status.Text=$script:Words.selected+$script:Names[$script:Selected]})
 [void]$colorPanel.Controls.Add($sw)
}
[void](New-Tool ("☺ "+$script:Words.hero) {Apply-Stencil "hero"} 100)
[void](New-Tool ("♣ "+$script:Words.tree) {Apply-Stencil "tree"} 90)
[void](New-Tool ("◆ "+$script:Words.rock) {Apply-Stencil "rock"} 90)
[void](New-Tool ("↶ "+$script:Words.clear) {for($x=0;$x -lt $script:W;$x++){for($y=0;$y -lt $script:H;$y++){$script:Pixels[$x,$y]=0}};$canvas.Invalidate()} 115)
[void](New-Tool ("▣ "+$script:Words.save) {
 $d=New-Object System.Windows.Forms.SaveFileDialog;$d.Filter="N.U Pixel (*.nupixel)|*.nupixel";$d.DefaultExt="nupixel";$d.AddExtension=$true
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){
  $xml=New-Object Xml.XmlDocument;$root=$xml.CreateElement("NUPixel");$root.SetAttribute("schema","1");$root.SetAttribute("width","16");$root.SetAttribute("height","16");$root.SetAttribute("role",$script:CharacterRole);$xml.AppendChild($root)|Out-Null
  for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){if($script:Pixels[$x,$y] -ne 0){$e=$xml.CreateElement("P");$e.SetAttribute("x",[string]$x);$e.SetAttribute("y",[string]$y);$e.SetAttribute("c",[string]($script:Pixels[$x,$y]));$root.AppendChild($e)|Out-Null}}}
  $xml.Save($d.FileName);$script:Project=$d.FileName;$status.Text=$script:Words.saved
 };$d.Dispose()
} 90)
[void](New-Tool ("▤ "+$script:Words.open) {
 $d=New-Object System.Windows.Forms.OpenFileDialog;$d.Filter="N.U Pixel (*.nupixel)|*.nupixel"
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){try{$xml=New-Object Xml.XmlDocument;$xml.Load($d.FileName);if($xml.DocumentElement.Name -ne "NUPixel" -or $xml.DocumentElement.GetAttribute("schema") -ne "1"){throw "format"}
  for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){$script:Pixels[$x,$y]=0}}
  foreach($e in $xml.SelectNodes("/NUPixel/P")){$x=[int]$e.GetAttribute("x");$y=[int]$e.GetAttribute("y");$c=[int]$e.GetAttribute("c");if($x -lt 0 -or $x -gt 15 -or $y -lt 0 -or $y -gt 15 -or $c -lt 1 -or $c -gt 10){throw "bounds"};$script:Pixels[$x,$y]=$c}
  $script:Project=$d.FileName
  $savedRole=$xml.DocumentElement.GetAttribute("role")
  if([string]::IsNullOrEmpty($savedRole)){$savedRole="Player"}
  if($script:RoleCodes -notcontains $savedRole){throw "role"}
  $script:CharacterRole=$savedRole;$roleBox.SelectedIndex=[Array]::IndexOf($script:RoleCodes,$savedRole)
  $canvas.Invalidate();$status.Text=$script:Words.opened
 }catch{[System.Windows.Forms.MessageBox]::Show($script:Words.invalid,"N.U")|Out-Null}};$d.Dispose()
} 90)
[void](New-Tool ("▧ "+$script:Words.export) {
 $d=New-Object System.Windows.Forms.SaveFileDialog;$d.Filter="PNG image (*.png)|*.png";$d.DefaultExt="png";$d.AddExtension=$true
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){$bmp=New-Object System.Drawing.Bitmap(256,256);$g=[System.Drawing.Graphics]::FromImage($bmp);$g.Clear([System.Drawing.Color]::Transparent);for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){$c=$script:Pixels[$x,$y];if($c -gt 0){$b=New-Object System.Drawing.SolidBrush($script:Palette[$c]);$g.FillRectangle($b,$x*16,$y*16,16,16);$b.Dispose()}}};$bmp.Save($d.FileName,[System.Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$bmp.Dispose();$status.Text=$script:Words.png};$d.Dispose()
} 105)

$canvas.Add_Paint({
 $g=$_.Graphics;$g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::None
 $cell=[Math]::Min([int]($canvas.ClientSize.Width/16),[int]($canvas.ClientSize.Height/16));if($cell -lt 8){$cell=8}
 $left=[int](($canvas.ClientSize.Width-($cell*16))/2);$topY=[int](($canvas.ClientSize.Height-($cell*16))/2)
 for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){
  $r=New-Object System.Drawing.Rectangle(($left+$x*$cell),($topY+$y*$cell),$cell,$cell)
  if($script:Pixels[$x,$y] -eq 0){$fill= if((($x+$y)%2) -eq 0){[System.Drawing.Color]::FromArgb(245,248,250)}else{[System.Drawing.Color]::FromArgb(231,237,242)}}else{$fill=$script:Palette[$script:Pixels[$x,$y]]}
  $b=New-Object System.Drawing.SolidBrush($fill);$g.FillRectangle($b,$r);$b.Dispose()
  $p=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(205,215,222));$g.DrawRectangle($p,$r);$p.Dispose()
 }}
})
$canvas.Add_MouseDown({$cell=[Math]::Min([int]($canvas.ClientSize.Width/16),[int]($canvas.ClientSize.Height/16));if($cell -lt 8){$cell=8};$left=[int](($canvas.ClientSize.Width-($cell*16))/2);$topY=[int](($canvas.ClientSize.Height-($cell*16))/2);$x=[int](($_.X-$left)/$cell);$y=[int](($_.Y-$topY)/$cell);if($x -ge 0 -and $x -lt 16 -and $y -ge 0 -and $y -lt 16){Set-Pixel $x $y $script:Selected}})
$canvas.Add_MouseMove({if($_.Button -eq [System.Windows.Forms.MouseButtons]::Left){$cell=[Math]::Min([int]($canvas.ClientSize.Width/16),[int]($canvas.ClientSize.Height/16));if($cell -lt 8){$cell=8};$left=[int](($canvas.ClientSize.Width-($cell*16))/2);$topY=[int](($canvas.ClientSize.Height-($cell*16))/2);$x=[int](($_.X-$left)/$cell);$y=[int](($_.Y-$topY)/$cell);if($x -ge 0 -and $x -lt 16 -and $y -ge 0 -and $y -lt 16){Set-Pixel $x $y $script:Selected}}})
Apply-Stencil "hero"
[void]$form.ShowDialog()
