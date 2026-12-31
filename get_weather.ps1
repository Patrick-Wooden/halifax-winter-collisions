foreach ($year in 2018..2026) {
    $url = "https://climate.weather.gc.ca/climate_data/bulk_data_e.html?format=csv&stationID=50620&Year=$year&Month=1&Day=1&timeframe=2"
    Invoke-WebRequest $url -OutFile "data/weather_$year.csv" -UseBasicParsing
    Write-Host "$year done"
    Start-Sleep -Seconds 1
}