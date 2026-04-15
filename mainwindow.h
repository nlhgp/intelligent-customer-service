#ifndef MAINWINDOW_H
#define MAINWINDOW_H

#include <QMainWindow>
#include <src/widgets/ListItemWidgets.h>
#include <time.h>
#include <QDateTime>
#include <QMouseEvent>
#include<QNetworkRequest>
#include <QNetworkReply>
#include <QJsonArray>    // 添加这一行
#include <QJsonObject>   // 通常也需要
#include <QJsonDocument> // 处理 JSON 文档
#include <QJsonValue>    // JSON 值
#include <QJsonParseError>

QT_BEGIN_NAMESPACE
namespace Ui {
class MainWindow;
}
QT_END_NAMESPACE

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    MainWindow(QWidget *parent = nullptr);
    QString get_avatar_path(){return avatar_path;}
    ~MainWindow();

private slots:
    void DeepSeek(MessageWidget *widget);
    void send_message();
    void onAction1Triggered();//表情
    void onAction2Triggered();
    void onAction3Triggered();
    void onAction4Triggered();

private:
    void add_chat(MessageWidget *f);
    QString generatePrompt(const QString& scenarioName,
                          const QStringList& industries,
                          const QStringList& functions,
                          const QStringList& values,
                          const QString& customInstruction = "");
    Ui::MainWindow *ui;
    QString username = "nlhgp";
    QString avatar_path = ":/photo/resources/images/me.jpeg";
    QNetworkAccessManager* manager;
};
#endif // MAINWINDOW_H
