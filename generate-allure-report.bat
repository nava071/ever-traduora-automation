@echo off
REM Generate Allure HTML report from test results and open in browser
REM Usage: generate-allure-report.bat

echo Generating Allure report...
allure generate reports/allure-results -o reports/allure-report --clean

if %errorlevel% equ 0 (
    echo.
    echo Report generated successfully!
    echo Opening Allure report in browser...
    allure open reports/allure-report
) else (
    echo.
    echo Failed to generate Allure report.
    echo Make sure you have run tests first with: pytest --alluredir=reports/allure-results
)