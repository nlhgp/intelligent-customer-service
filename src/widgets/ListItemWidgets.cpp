#include "ListItemWidgets.h"
#include "qevent.h"
#include <QPixmap>
#include <QHBoxLayout>
#include <QVBoxLayout>
#include <QListWidget>
#include <QMouseEvent>

// ==================== ListItemWidget 实现 ====================

ListItemWidget::ListItemWidget(QWidget* parent)
    : QWidget(parent)
{}

void ListItemWidget::createCommonComponents()
{
    m_mainLayout = new QHBoxLayout(this);
    m_avatarLabel = new QLabel();
    m_nameLabel = new QLabel();

    m_avatarLabel->setFixedSize(40, 40);
    m_avatarLabel->setScaledContents(true);
}

void ListItemWidget::updateData(const QString& imagePath, const QString& name, const QString& additionalInfo)
{
    if(imagePath == "null")
    {
        // 调整图像大小（例如40x40像素）
        m_imagePath = ":/new/prefix1/photos/bear.jpeg";
    }
    else
    {
        m_imagePath = imagePath;
    }
    m_name = name;

    QPixmap pixmap(m_imagePath);
    if (!pixmap.isNull()) {
        m_avatarLabel->setPixmap(pixmap.scaled(40, 40, Qt::KeepAspectRatio, Qt::SmoothTransformation));
    }
    m_nameLabel->setText(name);
}

// ==================== BasicInfoItem 实现 ====================

BasicInfoItem::BasicInfoItem(QWidget* parent)
    : ListItemWidget(parent)
{
    setupUI();
}

void BasicInfoItem::setupUI()
{
    createCommonComponents();
    m_mainLayout->addStretch();
}

void BasicInfoItem::updateData(const QString& imagePath, const QString& name, const QString& additionalInfo)
{
    ListItemWidget::updateData(imagePath, name, additionalInfo);
}

void BasicInfoItem::mousePressEvent(QMouseEvent* event)
{
    if (event->button() == Qt::LeftButton) {
        emit itemClicked();
    }
    QWidget::mousePressEvent(event);
}

// ==================== MessageWidget 实现 ====================

MessageWidget::MessageWidget(const QString& imagePath, const QString& name, const QString& message, bool is_me, bool is_photo, QWidget* parent)
    : BasicInfoItem(parent), m_message(message), m_isMe(is_me)
{
    this->m_isMe = is_me;
    this->m_isPhoto = is_photo;
    setupUI();
    updateData(imagePath, name, message);
}

void MessageWidget::setupUI()
{
    m_messageLabel = new QLabel();
    m_textLayout = new QVBoxLayout();

    // 创建一个垂直布局来包装头像，实现顶部对齐
    QVBoxLayout* avatarLayout = new QVBoxLayout();
    avatarLayout->addWidget(m_avatarLabel);
    avatarLayout->addStretch();  // 添加弹性空间，将头像推到顶部
    avatarLayout->setContentsMargins(0, 0, 0, 0);

    if(this->m_isMe)
    {
        avatarLayout->setAlignment(Qt::AlignTop | Qt::AlignRight);
        m_messageLabel->setObjectName("messageLabel");
        m_mainLayout->addStretch(100);
        m_nameLabel->setMaximumHeight(20);
        m_nameLabel->setAlignment(Qt::AlignRight);
        m_textLayout->addWidget(m_nameLabel);
        m_textLayout->addWidget(m_messageLabel);
        m_mainLayout->addLayout(m_textLayout);
        m_mainLayout->addLayout(avatarLayout);
        m_avatarLabel->setAlignment(Qt::AlignTop);
    }
    else
    {
        m_avatarLabel->setAlignment(Qt::AlignTop);
        avatarLayout->setAlignment(Qt::AlignTop | Qt::AlignLeft);
        m_mainLayout->addLayout(avatarLayout);
        m_messageLabel->setObjectName("messageLabel");
        m_nameLabel->setMaximumHeight(20);
        m_textLayout->addWidget(m_nameLabel);
        m_textLayout->addWidget(m_messageLabel);
        m_mainLayout->addLayout(m_textLayout);
        m_nameLabel->setAlignment(Qt::AlignLeft);
        m_mainLayout->addStretch(100);
    }

    if(this->type == 'w')
    {
        Wechat_model();
    }
    else if(this->type == 'q')
    {
        QQ_model();
    }
    else if(this->type == 'n')
    {
        night_model();
    }
    
    m_mainLayout->addStretch();
}

void MessageWidget::QQ_model(){
    this->type = 'q';
    if(this->m_isMe && this->m_messageLabel)
    {
        this->m_messageLabel->setStyleSheet("background-color: #28c1fd;"
                                            "padding:7px;"
                                            "border-radius: 5px;");
    }
    else if(this->m_messageLabel)
    {
        this->m_messageLabel->setStyleSheet("background-color:#ffffff;"
                                            "padding:7px;"
                                            "border-radius: 5px;");
    }
}
void MessageWidget::Wechat_model(){
    this->type = 'w';
    if(this->m_isMe && this->m_messageLabel)
    {
        this->m_messageLabel->setStyleSheet("background-color:#95ec69;"
                                            "padding:7px;"
                                            "border-radius: 5px;");
    }
    else if(this->m_messageLabel)
    {
        this->m_messageLabel->setStyleSheet("background-color:#ffffff;"
                                            "padding:7px;"
                                            "border-radius: 5px;");
    }
}
void MessageWidget::night_model(){
    this->type = 'n';
    if(this->m_isMe && this->m_messageLabel)
    {
        this->m_messageLabel->setStyleSheet("background-color:#404142;"
                                            "padding:7px;"
                                            "border-radius: 5px;"
                                            "color:#ffffff");
    }
    else if(this->m_messageLabel)
    {
        this->m_messageLabel->setStyleSheet("background-color:#ffffff;"
                                            "padding:7px;"
                                            "border-radius: 5px;");
    }
}

void MessageWidget::updateData(const QString& imagePath, const QString& name, const QString& additionalInfo)
{
    BasicInfoItem::updateData(imagePath, name, additionalInfo);
    
    // 计算高度逻辑
    const int MAX_WIDTH = 400;  // 聊天气泡最大宽度
    const int MARGIN = 40;
    const int PADDING_SINGLE = 8;   // 单行文本的边距
    const int PADDING_MULTI = 14;   // 多行文本的边距

    m_messageLabel->setMaximumWidth(MAX_WIDTH);
    m_messageLabel->setText(m_message);
    
    // 设置自动换行
    m_messageLabel->setSizePolicy(QSizePolicy::Expanding, QSizePolicy::Preferred);
    m_messageLabel->setWordWrap(true);
    
    // 强制布局计算
    m_messageLabel->adjustSize();
    
    // 只根据QLabel实际高度判断是否为多行
    bool isMultiLine = m_messageLabel->height() > 35;  // 单行文本高度通常20-22px
    qDebug() << m_messageLabel->height();
    int padding = isMultiLine ? PADDING_MULTI : PADDING_SINGLE;
    
    // 考虑QLabel的内边距，确保文本完全可见
    m_calculatedHeight = m_messageLabel->height() + padding + MARGIN;
    this->setFixedHeight(m_calculatedHeight);
}

void MessageWidget::add_text(QString content)
{
    QString txt = m_messageLabel->text();
    m_messageLabel->setText(txt + content);
    
    // 计算高度逻辑
    const int MAX_WIDTH = 400;  // 聊天气泡最大宽度
    const int MARGIN = 40;
    const int PADDING_SINGLE = 8;   // 单行文本的边距
    const int PADDING_MULTI = 14;   // 多行文本的边距
    
    // 确保设置正确的最大宽度
    m_messageLabel->setMaximumWidth(MAX_WIDTH);
    
    // 强制布局更新
    m_messageLabel->updateGeometry();
    m_messageLabel->adjustSize();
    
    // 确保布局完全更新
    m_messageLabel->setSizePolicy(QSizePolicy::Expanding, QSizePolicy::Minimum);
    
    // 只根据QLabel实际高度判断是否为多行
    bool isMultiLine = m_messageLabel->height() > 25;  // 单行文本高度通常20-22px
    int padding = isMultiLine ? PADDING_MULTI : PADDING_SINGLE;
    
    // 考虑QLabel的内边距，确保文本完全可见
    m_calculatedHeight = m_messageLabel->height() + padding + MARGIN;
    
    // 更新MessageWidget高度
    this->setFixedHeight(m_calculatedHeight);
    
    // 更新父级ListWidgetItem的高度
    // 通过遍历父级链找到ListWidget
    QWidget* parent = this->parentWidget();
    while (parent) {
        QListWidget* listWidget = qobject_cast<QListWidget*>(parent);
        if (listWidget) {
            // 查找对应的ListWidgetItem
            for (int i = 0; i < listWidget->count(); i++) {
                QListWidgetItem* item = listWidget->item(i);
                if (item && listWidget->itemWidget(item) == this) {
                    // 更新ListWidgetItem的高度
                    item->setSizeHint(QSize(100, m_calculatedHeight));
                    // 强制更新布局
                    listWidget->updateGeometry();
                    break;
                }
            }
            break;
        }
        parent = parent->parentWidget();
    }
}
