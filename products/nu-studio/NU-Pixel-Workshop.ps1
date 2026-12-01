# N.U Pixel Workshop 0.2 - offline pixel-art creator
# Windows PowerShell 2.0 / .NET Framework 3.5+ target; validate on real Windows 7 x86/x64.
$ErrorActionPreference = "Stop"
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
$script:Names=@("پاک‌کن","ذغالی","سفید","قرمز","نارنجی","زرد","سبز","آبی","بنفش","قهوه‌ای","صورتی")
$script:Selected=6; $script:Project=""
$form=New-Object System.Windows.Forms.Form
$form.Text="N.U | کارگاه پیکسل و نقاشی"
$form.StartPosition="CenterScreen";$form.Size=New-Object System.Drawing.Size(850,650);$form.MinimumSize=New-Object System.Drawing.Size(760,590)
$form.BackColor=[System.Drawing.Color]::FromArgb(241,246,250);$form.Font=New-Object System.Drawing.Font("Tahoma",9)
$header=New-Object System.Windows.Forms.Label;$header.Dock="Top";$header.Height=48;$header.Text="✦  کارگاه ساخت دنیای من     |     یک رنگ بردار و روی بوم بکش";$header.TextAlign="MiddleCenter";$header.Font=New-Object System.Drawing.Font("Tahoma",13,[System.Drawing.FontStyle]::Bold);$header.ForeColor=[System.Drawing.Color]::FromArgb(42,72,100);$form.Controls.Add($header)
$tools=New-Object System.Windows.Forms.FlowLayoutPanel;$tools.Dock="Top";$tools.Height=92;$tools.WrapContents=$true;$tools.BackColor=[System.Drawing.Color]::FromArgb(224,237,245);$form.Controls.Add($tools)
$canvas=New-Object System.Windows.Forms.Panel;$canvas.Dock="Fill";$canvas.BackColor=[System.Drawing.Color]::White;$canvas.Margin=New-Object System.Windows.Forms.Padding(12);$form.Controls.Add($canvas)
$status=New-Object System.Windows.Forms.Label;$status.Dock="Bottom";$status.Height=32;$status.Text="بوم ۱۶ در ۱۶ • الگوها نقطهٔ شروع‌اند؛ همهٔ خانه‌ها قابل تغییرند";$status.TextAlign="MiddleCenter";$status.ForeColor=[System.Drawing.Color]::FromArgb(45,90,110);$form.Controls.Add($status)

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
 $canvas.Invalidate();$status.Text="الگوی آماده باز شد؛ رنگ‌ها و شکل را هر طور دوست داری عوض کن."
}
$colorPanel=New-Object System.Windows.Forms.FlowLayoutPanel;$colorPanel.AutoSize=$true;$colorPanel.WrapContents=$false;$colorPanel.Margin=New-Object System.Windows.Forms.Padding(4);[void]$tools.Controls.Add($colorPanel)
for($i=0;$i -lt $script:Palette.Count;$i++){
 $idx=$i;$sw=New-Object System.Windows.Forms.Button;$sw.Width=34;$sw.Height=34;$sw.Margin=New-Object System.Windows.Forms.Padding(3);$sw.FlatStyle="Flat"
 if($i -eq 0){$sw.Text="×";$sw.BackColor=[System.Drawing.Color]::White}else{$sw.BackColor=$script:Palette[$i]}
 $sw.Tag=$idx;$sw.Add_Click({$script:Selected=[int]$this.Tag;$status.Text="رنگ انتخاب شد: "+$script:Names[$script:Selected]})
 [void]$colorPanel.Controls.Add($sw)
}
[void](New-Tool "☺ قهرمان" {Apply-Stencil "hero"} 100)
[void](New-Tool "♣ درخت" {Apply-Stencil "tree"} 90)
[void](New-Tool "◆ سنگ" {Apply-Stencil "rock"} 90)
[void](New-Tool "↶ پاک‌کردن همه" {for($x=0;$x -lt $script:W;$x++){for($y=0;$y -lt $script:H;$y++){$script:Pixels[$x,$y]=0}};$canvas.Invalidate()} 115)
[void](New-Tool "▣ ذخیره" {
 $d=New-Object System.Windows.Forms.SaveFileDialog;$d.Filter="N.U Pixel (*.nupixel)|*.nupixel";$d.DefaultExt="nupixel";$d.AddExtension=$true
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){
  $xml=New-Object Xml.XmlDocument;$root=$xml.CreateElement("NUPixel");$root.SetAttribute("schema","1");$root.SetAttribute("width","16");$root.SetAttribute("height","16");$xml.AppendChild($root)|Out-Null
  for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){if($script:Pixels[$x,$y] -ne 0){$e=$xml.CreateElement("P");$e.SetAttribute("x",[string]$x);$e.SetAttribute("y",[string]$y);$e.SetAttribute("c",[string]($script:Pixels[$x,$y]));$root.AppendChild($e)|Out-Null}}}
  $xml.Save($d.FileName);$script:Project=$d.FileName;$status.Text="آفرین! طرح تو ذخیره شد."
 };$d.Dispose()
} 90)
[void](New-Tool "▤ بازکردن" {
 $d=New-Object System.Windows.Forms.OpenFileDialog;$d.Filter="N.U Pixel (*.nupixel)|*.nupixel"
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){try{$xml=New-Object Xml.XmlDocument;$xml.Load($d.FileName);if($xml.DocumentElement.Name -ne "NUPixel" -or $xml.DocumentElement.GetAttribute("schema") -ne "1"){throw "format"}
  for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){$script:Pixels[$x,$y]=0}}
  foreach($e in $xml.SelectNodes("/NUPixel/P")){$x=[int]$e.GetAttribute("x");$y=[int]$e.GetAttribute("y");$c=[int]$e.GetAttribute("c");if($x -lt 0 -or $x -gt 15 -or $y -lt 0 -or $y -gt 15 -or $c -lt 1 -or $c -gt 10){throw "bounds"};$script:Pixels[$x,$y]=$c}
  $script:Project=$d.FileName;$canvas.Invalidate();$status.Text="طرح تو دوباره باز شد."
 }catch{[System.Windows.Forms.MessageBox]::Show("این فایل طرح معتبر نیست.","N.U")|Out-Null}};$d.Dispose()
} 90)
[void](New-Tool "▧ خروجی PNG" {
 $d=New-Object System.Windows.Forms.SaveFileDialog;$d.Filter="PNG image (*.png)|*.png";$d.DefaultExt="png";$d.AddExtension=$true
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){$bmp=New-Object System.Drawing.Bitmap(256,256);$g=[System.Drawing.Graphics]::FromImage($bmp);$g.Clear([System.Drawing.Color]::Transparent);for($x=0;$x -lt 16;$x++){for($y=0;$y -lt 16;$y++){$c=$script:Pixels[$x,$y];if($c -gt 0){$b=New-Object System.Drawing.SolidBrush($script:Palette[$c]);$g.FillRectangle($b,$x*16,$y*16,16,16);$b.Dispose()}}};$bmp.Save($d.FileName,[System.Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$bmp.Dispose();$status.Text="تصویر PNG آماده شد."};$d.Dispose()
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
