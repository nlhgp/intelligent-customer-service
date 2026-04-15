@echo off
echo ========================================
echo  重新编译AI_chat项目
echo ========================================
echo.

cd /d "D:\QT\test\AI_chat\build\Desktop_Qt_6_5_3_MSVC2019_64bit-Debug"

echo 正在清理旧的编译文件...
nmake clean
if %errorlevel% neq 0 (
    echo 清理失败，请检查错误
    pause
    exit /b 1
)

echo.
echo 清理完成，开始重新编译...
nmake
if %errorlevel% neq 0 (
    echo 编译失败，请检查错误
    pause
    exit /b 1
)

echo.
echo ========================================
echo  编译成功！
echo ========================================
echo.
echo 启动应用程序...
start debug\AI_chat.exe

echo.
echo 应用程序已启动
pause