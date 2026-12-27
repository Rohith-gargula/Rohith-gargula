$ErrorActionPreference = 'Stop'
$user = 'Rohith-gargula'
$headers = @{ 'User-Agent' = 'profile-readme' }
if ($env:GITHUB_TOKEN) { $headers.Authorization = "Bearer $env:GITHUB_TOKEN" }
$repos = Invoke-RestMethod -Headers $headers -Uri "https://api.github.com/users/$user/repos?per_page=100&sort=pushed"
$lines = $repos | Where-Object { -not $_.fork -and $_.name -ne $user } | Select-Object -First 5 | ForEach-Object {
    "- [$($_.name)]($($_.html_url)) - $(([datetime]$_.pushed_at).ToString('yyyy-MM-dd'))"
}
$path = (Resolve-Path 'README.md').Path
$text = [IO.File]::ReadAllText($path, [Text.Encoding]::UTF8)
$start = '<!--RECENT:START-->'
$i = $text.IndexOf($start)
$j = $text.IndexOf('<!--RECENT:END-->')
if ($i -lt 0 -or $j -lt $i) { throw 'RECENT markers not found.' }
$new = $text.Substring(0, $i + $start.Length) + "`n" + ($lines -join "`n") + "`n" + $text.Substring($j)
[IO.File]::WriteAllText($path, $new, (New-Object Text.UTF8Encoding($false)))