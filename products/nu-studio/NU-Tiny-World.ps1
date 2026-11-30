# N.U Tiny World - native Windows Forms prototype
# Target: Windows PowerShell 2.0 / .NET Framework 3.5+ (physical validation required)
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()

$script:Cols = 12
$script:Rows = 8
$script:Cell = 48
$script:World = New-Object 'string[,]' 12,8
$script:Tool = "tree"
$script:Playing = $false
$script:PlayerX = 1
$script:PlayerY = 1
$script:ProjectPath = ""
for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$script:World[$x,$y]="empty"}}
$script:World[3,2]="star"; $script:World[7,4]="water"

$form=New-Object System.Windows.Forms.Form
$form.Text="N.U Tiny World | دنیای کوچک من"
$form.StartPosition="CenterScreen"
$form.Size=New-Object System.Drawing.Size(850,560)
$form.MinimumSize=New-Object System.Drawing.Size(760,520)
$form.BackColor=[System.Drawing.Color]::FromArgb(20,31,48)
$form.ForeColor=[System.Drawing.Color]::White
$form.Font=New-Object System.Drawing.Font("Tahoma",9)
$form.KeyPreview=$true

$top=New-Object System.Windows.Forms.FlowLayoutPanel
$top.Dock="Top"; $top.Height=82; $top.WrapContents=$true
$top.BackColor=[System.Drawing.Color]::FromArgb(29,45,65)
$form.Controls.Add($top)

function Add-ToolButton($caption,$tool){
 $b=New-Object System.Windows.Forms.Button
 $b.Text=$caption; $b.Width=112; $b.Height=34
 $b.Margin=New-Object System.Windows.Forms.Padding(5)
 $b.Tag=$tool
 $b.Add_Click({$script:Tool=[string]$this.Tag})
 [void]$top.Controls.Add($b)
}
Add-ToolButton "درخت" "tree"
Add-ToolButton "ستاره" "star"
Add-ToolButton "آب" "water"
Add-ToolButton "پاک‌کن" "empty"

$save=New-Object System.Windows.Forms.Button
$save.Text="ذخیره پروژه";$save.Width=105;$save.Height=34;$save.Margin=New-Object System.Windows.Forms.Padding(5)
[void]$top.Controls.Add($save)
$open=New-Object System.Windows.Forms.Button
$open.Text="بازکردن پروژه";$open.Width=105;$open.Height=34;$open.Margin=New-Object System.Windows.Forms.Padding(5)
[void]$top.Controls.Add($open)
$play=New-Object System.Windows.Forms.Button
$play.Text="شروع بازی";$play.Width=105;$play.Height=34;$play.Margin=New-Object System.Windows.Forms.Padding(5)
[void]$top.Controls.Add($play)

$hint=New-Object System.Windows.Forms.Label
$hint.Dock="Bottom";$hint.Height=34;$hint.TextAlign="MiddleLeft"
$hint.Text="ابزار را انتخاب کن و روی خانه‌ها کلیک کن. برای حرکت در حالت بازی از کلیدهای جهت‌نما استفاده کن."
$form.Controls.Add($hint)

$canvas=New-Object System.Windows.Forms.Panel
$canvas.Dock="Fill";$canvas.BackColor=[System.Drawing.Color]::FromArgb(35,58,66)
$form.Controls.Add($canvas)

$canvas.Add_Paint({
 $g=$_.Graphics
 $g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 for($x=0;$x -lt $script:Cols;$x++){
  for($y=0;$y -lt $script:Rows;$y++){
   $r=New-Object System.Drawing.Rectangle(($x*$script:Cell),($y*$script:Cell),$script:Cell,$script:Cell)
   $fill=[System.Drawing.Color]::FromArgb(70,105,91)
   $item=$script:World[$x,$y]
   if($item -eq "water"){$fill=[System.Drawing.Color]::FromArgb(45,105,170)}
   if($item -eq "tree"){$fill=[System.Drawing.Color]::FromArgb(48,105,65)}
   if($item -eq "star"){$fill=[System.Drawing.Color]::FromArgb(160,135,45)}
   $brush=New-Object System.Drawing.SolidBrush($fill);$g.FillRectangle($brush,$r);$brush.Dispose()
   $pen=New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(115,145,145));$g.DrawRectangle($pen,$r);$pen.Dispose()
   $mark=""
   if($item -eq "tree"){$mark="T"}
   if($item -eq "star"){$mark="*"}
   if($item -eq "water"){$mark="~"}
   if($mark -ne ""){$font=New-Object System.Drawing.Font("Tahoma",18,[System.Drawing.FontStyle]::Bold);$tb=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White);$g.DrawString($mark,$font,$tb,$x*$script:Cell+15,$y*$script:Cell+9);$font.Dispose();$tb.Dispose()}
  }
 }
 $px=$script:PlayerX*$script:Cell+7;$py=$script:PlayerY*$script:Cell+7
 $pb=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(245,220,110))
 $g.FillEllipse($pb,$px,$py,34,34);$pb.Dispose()
 $pf=New-Object System.Drawing.Font("Tahoma",13,[System.Drawing.FontStyle]::Bold)
 $pt=New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(35,45,55))
 $g.DrawString("@",$pf,$pt,$px+8,$py+5);$pf.Dispose();$pt.Dispose()
})
$canvas.Add_MouseClick({
 if($script:Playing){return}
 $x=[int]($_.X/$script:Cell);$y=[int]($_.Y/$script:Cell)
 if($x -ge 0 -and $x -lt $script:Cols -and $y -ge 0 -and $y -lt $script:Rows){$script:World[$x,$y]=$script:Tool;$canvas.Invalidate()}
})
$play.Add_Click({
 $script:Playing=-not $script:Playing
 if($script:Playing){$play.Text="پایان بازی";$hint.Text="حالت بازی: با کلیدهای جهت‌نما حرکت کن و ستاره‌ها را جمع کن."}
 else{$play.Text="شروع بازی";$hint.Text="حالت ساخت: ابزار را انتخاب کن و روی خانه‌ها کلیک کن."}
 $canvas.Invalidate()
})
$form.Add_KeyDown({
 if(-not $script:Playing){return}
 $nx=$script:PlayerX;$ny=$script:PlayerY
 if($_.KeyCode -eq [System.Windows.Forms.Keys]::Left){$nx--}
 if($_.KeyCode -eq [System.Windows.Forms.Keys]::Right){$nx++}
 if($_.KeyCode -eq [System.Windows.Forms.Keys]::Up){$ny--}
 if($_.KeyCode -eq [System.Windows.Forms.Keys]::Down){$ny++}
 if($nx -ge 0 -and $nx -lt $script:Cols -and $ny -ge 0 -and $ny -lt $script:Rows){
  if($script:World[$nx,$ny] -ne "water"){$script:PlayerX=$nx;$script:PlayerY=$ny;if($script:World[$nx,$ny] -eq "star"){$script:World[$nx,$ny]="empty";$hint.Text="آفرین! یک ستاره جمع کردی."}}
 }
 $canvas.Invalidate()
})
$save.Add_Click({
 $d=New-Object System.Windows.Forms.SaveFileDialog
 $d.Filter="N.U Project (*.nuworld)|*.nuworld|XML file (*.xml)|*.xml"
 $d.DefaultExt="nuworld";$d.AddExtension=$true
 if($script:ProjectPath -ne ""){$d.FileName=[System.IO.Path]::GetFileName($script:ProjectPath)}
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){
  $xml=New-Object Xml.XmlDocument
  $root=$xml.CreateElement("NUWorld");$root.SetAttribute("schema","1");$xml.AppendChild($root)|Out-Null
  $world=$xml.CreateElement("Grid");$root.AppendChild($world)|Out-Null
  for($x=0;$x -lt $script:Cols;$x++){
   for($y=0;$y -lt $script:Rows;$y++){
    $cellKind = [string]($script:World.GetValue($x,$y))
    if($cellKind -ne "empty"){
     $e = $xml.CreateElement("Cell")
     $e.SetAttribute("x",[string]$x)
     $e.SetAttribute("y",[string]$y)
     $e.SetAttribute("kind",$cellKind)
     [void]$world.AppendChild($e)
    }
   }
  }
  $player=$xml.CreateElement("Player");$player.SetAttribute("x",[string]$script:PlayerX);$player.SetAttribute("y",[string]$script:PlayerY);$root.AppendChild($player)|Out-Null
  $xml.Save($d.FileName);$script:ProjectPath=$d.FileName;$hint.Text="پروژه ذخیره شد."
 }
 $d.Dispose()
})
$open.Add_Click({
 $d=New-Object System.Windows.Forms.OpenFileDialog
 $d.Filter="N.U Project (*.nuworld;*.xml)|*.nuworld;*.xml"
 if($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK){
  try{
   $xml=New-Object Xml.XmlDocument;$xml.Load($d.FileName)
   if($xml.DocumentElement.Name -ne "NUWorld" -or $xml.DocumentElement.GetAttribute("schema") -ne "1"){throw "Unsupported project format"}
   for($x=0;$x -lt $script:Cols;$x++){for($y=0;$y -lt $script:Rows;$y++){$script:World[$x,$y]="empty"}}
   foreach($cell in $xml.SelectNodes("/NUWorld/Grid/Cell")){
    $x=[int]$cell.GetAttribute("x");$y=[int]$cell.GetAttribute("y");$kind=$cell.GetAttribute("kind")
    if($x -lt 0 -or $x -ge $script:Cols -or $y -lt 0 -or $y -ge $script:Rows){throw "Cell is outside the grid"}
    if(@("tree","star","water") -notcontains $kind){throw "Unknown cell kind"}
    $script:World[$x,$y]=$kind
   }
   $p=$xml.SelectSingleNode("/NUWorld/Player")
   if($p){$script:PlayerX=[Math]::Max(0,[Math]::Min($script:Cols-1,[int]$p.GetAttribute("x")));$script:PlayerY=[Math]::Max(0,[Math]::Min($script:Rows-1,[int]$p.GetAttribute("y")))}
   $script:ProjectPath=$d.FileName;$hint.Text="پروژه باز شد.";$canvas.Invalidate()
  }catch{[System.Windows.Forms.MessageBox]::Show("این فایل پروژه معتبر نیست یا پشتیبانی نمی‌شود.","N.U Studio")|Out-Null}
 }
 $d.Dispose()
})
[void]$form.ShowDialog()
