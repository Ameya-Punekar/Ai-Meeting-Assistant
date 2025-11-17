# Cleanup Script for Meeting Minutes AI Project
# Removes temporary files, cache, and generated output files

Write-Host "Starting project cleanup..." -ForegroundColor Cyan

$projectRoot = "e:\Study\CrewAI\sample_project\meeting_minutes\meeting_minutes"
Set-Location $projectRoot

$removedCount = 0

# 1. Remove Python cache files
Write-Host "`nRemoving Python cache files..." -ForegroundColor Yellow
$pycacheFiles = Get-ChildItem -Path . -Recurse -Force -Directory -Filter "__pycache__"
foreach ($dir in $pycacheFiles) {
    Write-Host "  Removing: $($dir.FullName)" -ForegroundColor Gray
    Remove-Item -Path $dir.FullName -Recurse -Force
    $removedCount++
}

$pycFiles = Get-ChildItem -Path . -Recurse -Force -Filter "*.pyc"
foreach ($file in $pycFiles) {
    Write-Host "  Removing: $($file.FullName)" -ForegroundColor Gray
    Remove-Item -Path $file.FullName -Force
    $removedCount++
}

# 2. Remove audio chunk files (temporary files from processing)
Write-Host "`nRemoving temporary audio chunk files..." -ForegroundColor Yellow
$audioChunks = Get-ChildItem -Path . -Filter "audio_chunk_*.wav" -File
foreach ($file in $audioChunks) {
    Write-Host "  Removing: $($file.Name)" -ForegroundColor Gray
    Remove-Item -Path $file.FullName -Force
    $removedCount++
}

$chunks = Get-ChildItem -Path . -Filter "chunk_*.wav" -File
foreach ($file in $chunks) {
    Write-Host "  Removing: $($file.Name)" -ForegroundColor Gray
    Remove-Item -Path $file.FullName -Force
    $removedCount++
}

# 3. Remove generated output files (will be regenerated when app runs)
Write-Host "`nRemoving generated output files..." -ForegroundColor Yellow
$outputFiles = @(
    "action_items.txt",
    "sentiment.txt", 
    "summary.txt",
    "final_report.md",
    "meeting_minutes\action_items.txt",
    "meeting_minutes\sentiment.txt",
    "meeting_minutes\summary.txt"
)

foreach ($file in $outputFiles) {
    $fullPath = Join-Path $projectRoot $file
    if (Test-Path $fullPath) {
        Write-Host "  Removing: $file" -ForegroundColor Gray
        Remove-Item -Path $fullPath -Force
        $removedCount++
    }
}

# 4. Remove unnecessary documentation files (keep only essentials)
Write-Host "`nRemoving redundant documentation..." -ForegroundColor Yellow
$unnecessaryDocs = @(
    "RENAMING_CHANGES_SUMMARY.md",
    "PROJECT_SUMMARY.md",
    "STREAMLIT_IMPLEMENTATION.md",
    "crewai_flow.html",
    "BANNER.txt",
    "UI_MOCKUPS.md"
)

foreach ($file in $unnecessaryDocs) {
    $fullPath = Join-Path $projectRoot $file
    if (Test-Path $fullPath) {
        Write-Host "  Removing: $file" -ForegroundColor Gray
        Remove-Item -Path $fullPath -Force
        $removedCount++
    }
}

# 5. Remove overview.txt from parent directory
Write-Host "`nRemoving overview.txt from parent directory..." -ForegroundColor Yellow
$overviewPath = "e:\Study\CrewAI\sample_project\meeting_minutes\overview.txt"
if (Test-Path $overviewPath) {
    Write-Host "  Removing: overview.txt" -ForegroundColor Gray
    Remove-Item -Path $overviewPath -Force
    $removedCount++
}

# 6. Remove .env file (should not be committed - only .env.example should remain)
Write-Host "`nChecking for .env file..." -ForegroundColor Yellow
$envPath = Join-Path $projectRoot ".env"
if (Test-Path $envPath) {
    Write-Host "  ⚠️  Found .env file (should not be committed to GitHub)" -ForegroundColor Red
    $response = Read-Host "  Do you want to remove it? (y/n)"
    if ($response -eq 'y' -or $response -eq 'Y') {
        Remove-Item -Path $envPath -Force
        Write-Host "  .env removed" -ForegroundColor Green
        $removedCount++
    } else {
        Write-Host "  ⚠️  .env kept - Remember to NOT commit this to GitHub!" -ForegroundColor Yellow
    }
}

# Summary
Write-Host "`nCleanup complete!" -ForegroundColor Green
Write-Host "Total items removed: $removedCount" -ForegroundColor Cyan

# Show remaining structure
Write-Host "`nClean project structure:" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Get-ChildItem -Path $projectRoot -Name | Sort-Object | ForEach-Object {
    if (Test-Path (Join-Path $projectRoot $_) -PathType Container) {
        Write-Host "  [DIR] $_" -ForegroundColor Blue
    } else {
        Write-Host "  [FILE] $_" -ForegroundColor White
    }
}

Write-Host "`nYour project is ready for GitHub!" -ForegroundColor Green
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Review GITHUB_UPLOAD_CHECKLIST.md" -ForegroundColor White
Write-Host "  2. Replace README.md with README_GITHUB.md" -ForegroundColor White
Write-Host "  3. Update YOUR_USERNAME in README" -ForegroundColor White
Write-Host "  4. Commit and push to GitHub" -ForegroundColor White
