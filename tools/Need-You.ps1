# The Chief of Staff's call for Stewart (approved 2027-01-01): blinks, beeps twice, stays until clicked or two minutes.
# pwsh -NoProfile -STA -File tools/Need-You.ps1 -Need '<one short sentence>'
param([string]$Need = 'The Chief of Staff needs your answer.')
Add-Type -AssemblyName System.Windows.Forms, System.Drawing

$red = [Drawing.Color]::FromArgb(220, 38, 38)
$form = [Windows.Forms.Form]@{
    Text = 'Chief of Staff'; TopMost = $true; FormBorderStyle = 'FixedToolWindow'
    ClientSize = [Drawing.Size]::new(420, 120); StartPosition = 'Manual'; BackColor = $red
}
$area = [Windows.Forms.Screen]::PrimaryScreen.WorkingArea
$form.Location = [Drawing.Point]::new($area.Right - 440, $area.Bottom - 165)

$title = [Windows.Forms.Label]@{
    Text = 'ACTION NEEDED'; Dock = 'Top'; Height = 66; TextAlign = 'BottomCenter'
    Font = [Drawing.Font]::new('Segoe UI', 22, [Drawing.FontStyle]::Bold); ForeColor = 'White'
}
$detail = [Windows.Forms.Label]@{
    Text = $Need; Dock = 'Fill'; TextAlign = 'MiddleCenter'
    Font = [Drawing.Font]::new('Segoe UI', 11); ForeColor = 'White'
}
$form.Controls.Add($detail); $form.Controls.Add($title)
foreach ($c in $form, $title, $detail) { $c.Add_Click({ $form.Close() }) }

$script:ticks = 0
$timer = [Windows.Forms.Timer]@{ Interval = 400 }
$timer.Add_Tick({
    $script:ticks++
    # Blink for about five seconds, then stay red until clicked.
    $form.BackColor = if ($script:ticks -lt 14 -and $script:ticks % 2) { [Drawing.Color]::FromArgb(250, 204, 21) } else { $red }
    if ($script:ticks -ge 300) { $form.Close() }   # gives up after two minutes
})
$form.Add_Shown({
    $timer.Start()
    [Console]::Beep(880, 220); [Console]::Beep(880, 220)
})
[void]$form.ShowDialog()
