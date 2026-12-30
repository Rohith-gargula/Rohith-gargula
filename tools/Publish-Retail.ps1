$ErrorActionPreference = 'Stop'
$repo = 'Rohith-gargula/Retail-Retention-Analytics'
$site = 'https://rohith-gargula.github.io/Rohith-gargula/retail/'
$account = gh api user --jq .login
if ($account -ne 'Rohith-gargula') { throw 'Check the signed-in GitHub account.' }
$root = Join-Path "$HOME\Downloads" ("Retail_" + [guid]::NewGuid().ToString('N').Substring(0,8))
$source = "$root\source"
$project = "$root\Retail"
New-Item -ItemType Directory -Path $project | Out-Null
gh repo clone Rohith-gargula/Rohith-gargula $source
if ($LASTEXITCODE) {throw 'Clone failed.'}
git -C $source archive --format=zip -o "$root\release.zip" 3bef9309f1de17caa7e8ed79e2752a05a97a79dc RepeatPurchase docs/retail
if ($LASTEXITCODE) {throw 'Archive failed.'}
Expand-Archive "$root\release.zip" $project
Set-Location $project
Copy-Item 'RepeatPurchase\README.md' README.md
$readme = Get-Content README.md -Raw -Encoding UTF8
$readme = $readme -replace '\]\((?!https?://)','](RepeatPurchase/'
Set-Content README.md -Value $readme -Encoding UTF8
git init -b main
if ($LASTEXITCODE) {throw 'Git init failed.'}
git add README.md docs/retail/index.html
git add -- RepeatPurchase
if ($LASTEXITCODE) {throw 'Could not stage files.'}
git -c user.name="Rohith Goud Gargula" -c user.email="Rohith-gargula@users.noreply.github.com" commit -m "Publish retail retention study and campaign design"
if ($LASTEXITCODE) {throw 'Git commit failed.'}
Start-Process "$project\RepeatPurchase\PowerBI\Retention.pbip"
gh repo create $repo --public --source . --remote origin --push --homepage $site --description "Retail retention and campaign feasibility using Python, SQL and Power BI"
if ($LASTEXITCODE) {throw 'Repository creation or push failed. Check GitHub before retrying.'}
gh repo edit $repo --add-topic retail-analytics,python,sql,power-bi,customer-retention,rfm-analysis,ab-testing
gh api "repos/$repo/commits/main" --jq .html_url
