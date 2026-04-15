#include "mainwindow.h"
#include "src/widgets/ListItemWidgets.h"
#include "ui_mainwindow.h"

char MessageWidget::type = 'w';

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , ui(new Ui::MainWindow)
{
    ui->setupUi(this);
    setWindowTitle("ai客服助手");
    manager = new QNetworkAccessManager;
    //发消息
    connect(ui->sendButton,&QPushButton::clicked,this,&MainWindow::send_message);

    // 创建表情栏动作
    ui->qwqButton->setPopupMode(QToolButton::MenuButtonPopup);
    QMenu *menu = new QMenu;
    QAction *action1 = new QAction("😀", this);
    QAction *action2 = new QAction("🥵", this);
    QAction *action3 = new QAction("🙁", this);
    QAction *action4 = new QAction("🤗", this);

    // 将动作添加到菜单
    menu->addAction(action1);
    menu->addAction(action2);
    menu->addAction(action3);
    menu->addAction(action4);
    ui->qwqButton->setMenu(menu);

    // 连接动作的 triggered 信号到槽函数
    connect(action1, &QAction::triggered, this, &MainWindow::onAction1Triggered);
    connect(action2, &QAction::triggered, this, &MainWindow::onAction2Triggered);
    connect(action3, &QAction::triggered, this, &MainWindow::onAction3Triggered);
    connect(action4, &QAction::triggered, this, &MainWindow::onAction4Triggered);
}

MainWindow::~MainWindow()
{
    delete ui;
}

//表情
void MainWindow::onAction1Triggered()
{
    QString s=ui->sendline->toPlainText();
    s+="😀";
    ui->sendline->setText(s);
}
void MainWindow::onAction2Triggered()
{
    QString s=ui->sendline->toPlainText();
    s+="🥵";
    ui->sendline->setText(s);
}
void MainWindow::onAction3Triggered()
{
    QString s=ui->sendline->toPlainText();
    s+="🙁";
    ui->sendline->setText(s);
}
void MainWindow::onAction4Triggered()
{
    QString s=ui->sendline->toPlainText();
    s+="🤗";
    ui->sendline->setText(s);
}



//添加聊天记录
void MainWindow::add_chat(MessageWidget *f)
{
    // ui->chatlist->addItem(QDateTime::currentDateTime().toString("yyyy-MM-dd hh:mm:ss"));//添加消息时间,此逻辑已淘汰
    static time_t time0 = 0;
    // 获取当前时间
    time_t time1 = time0;
    time(&time0);
    if(!time1 || time1-time0 > 180000)
    {
        // 添加项并设置右对齐
        QListWidgetItem* timeWidget = new QListWidgetItem(QDateTime::currentDateTime().toString("yyyy-MM-dd hh:mm:ss"));
        timeWidget->setTextAlignment(Qt::AlignCenter | Qt::AlignVCenter);  //居中
        ui->chatlist->addItem(timeWidget);
    }
    //添加聊天记录
    QListWidgetItem *item=new QListWidgetItem(ui->chatlist);
    item->setSizeHint(QSize(100,f->get_height()));
    item->setFlags(Qt::NoItemFlags);  // 禁用选中效果
    ui->chatlist->setItemWidget(item,f);
    ui->chatlist->scrollToBottom(); // 添加后滚动到底部
}

//发送文字消息
void MainWindow::send_message()
{
    if(ui->sendline->toPlainText().length()!=0)
    {
        // QString chat = this->username;
        MessageWidget *f = NULL;
        // chat += ":" + ui->sendline->toPlainText();
        f = new MessageWidget(this->get_avatar_path(),this->username,ui->sendline->toPlainText(),true);
        this->add_chat(f);
        // chat += " 对 ";
        // chat += ui->ipline->text();
        // chat += " 说：";
        // chat += ui->sendline->toPlainText();
        f = new MessageWidget(":/photo/resources/images/ds.png","智能ai客服","...",false);
        DeepSeek(f);
        this->add_chat(f);
        ui->sendline->clear();
    }
}



// 生成调用大模型API的prompt
// scenarioName: 场景名称（如"宿州市企业客服大模型"）
// industries: 适用行业列表
// functions: 功能列表
// values: 价值列表
// customInstruction: 自定义指令（可选）
QString MainWindow::generatePrompt(const QString& scenarioName,
                                   const QStringList& industries,
                                   const QStringList& functions,
                                   const QStringList& values,
                                   const QString& customInstruction)
{
    QString prompt = QString("=== %1 (RAG + Agent) ===\n\n").arg(scenarioName);

    prompt += "【适用场景】\n";
    for (int i = 0; i < industries.size(); i++) {
        prompt += QString("- %1\n").arg(industries[i]);
    }

    prompt += "\n【功能】\n";
    for (int i = 0; i < functions.size(); i++) {
        prompt += QString("- %1\n").arg(functions[i]);
    }

    prompt += "\n【价值】\n";
    for (int i = 0; i < values.size(); i++) {
        prompt += QString("- %1\n").arg(values[i]);
    }

    if (!customInstruction.isEmpty()) {
        prompt += "\n【特殊指令】\n";
        prompt += customInstruction;
    }

    prompt += "\n\n你现在服务的用户名是：" + this->username + "\n";
    prompt += "以下是我们双方的聊天记录：\n\"";

    for (int i = 1; i < ui->chatlist->count(); i+=2) {
        QListWidgetItem* item = ui->chatlist->item(i);
        MessageWidget* itemWidget = (MessageWidget*)ui->chatlist->itemWidget(item);
        prompt += itemWidget->get_message();
    }

    prompt += "\"\n如果引号内为空，则还没有消息记录。";
    prompt += "\n\n请根据上述信息，以专业、友好的方式回复用户的咨询。";

    return prompt;
}

//聊天助手，接入本地Python服务
void MainWindow::DeepSeek(MessageWidget *widget)
{
    /*
     * 头部分
     */
    QNetworkRequest request;
    request.setUrl(QUrl("http://localhost:8000/api/chat"));
    request.setHeader(QNetworkRequest::ContentTypeHeader,"application/json");
    request.setRawHeader("Accept","application/json");

    /*
     * json对象
     */
    QJsonObject requestBody;
    requestBody["query"] = ui->sendline->toPlainText();
    requestBody["user_id"] = "2";  // 使用数据库中agent用户的ID
    requestBody["session_id"] = QString("session_%1").arg(QDateTime::currentMSecsSinceEpoch());

    //发送请求
    QNetworkReply *reply = manager->post(request,QJsonDocument(requestBody).toJson());
    connect(reply,&QNetworkReply::readyRead,this,[=]{
        // 直接读取流式响应
        QByteArray data = reply->readAll();
        if(!data.isEmpty())
        {
            QString content = QString::fromUtf8(data);
            if(widget->get_messageLabel()->text()=="...")
            {
                widget->get_messageLabel()->setText("");
            }
            if(!content.isEmpty())
            {
                widget->add_text(content);
            }
        }
    });
    connect(reply,&QNetworkReply::finished,this,[=] {
        reply->deleteLater();
    });
}
