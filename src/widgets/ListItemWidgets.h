#ifndef LISTITEMWIDGETS_H
#define LISTITEMWIDGETS_H

//QPushButton属于QWidget
//定义列表项，采用 设计模式——组合模式
#include <QPushButton>
#include <QLabel>
#include <QHBoxLayout>
#include <QVBoxLayout>
#include <QPixmap>

// 抽象基类 - 列表项组件
class ListItemWidget : public QWidget
{
    Q_OBJECT
public:
    explicit ListItemWidget(QWidget* parent = nullptr);
    //virtual ~ListItemWidget() = default;

    // 公共接口
    virtual void setupUI() = 0;
    virtual void updateData(const QString& imagePath, const QString& name, const QString& additionalInfo = "");

    QString getName() const { return m_name; }
    QString getImagePath() const { return m_imagePath; }
    QString getId() const { return m_id; }

protected:
    // 公共组件 - 使用组合模式
    QLabel* m_avatarLabel = nullptr;
    QLabel* m_nameLabel = nullptr;
    QHBoxLayout* m_mainLayout = nullptr;

    QString m_imagePath;
    QString m_name;
    QString m_id;

    void createCommonComponents();
};

// 基础信息项（头像+昵称）
class BasicInfoItem : public ListItemWidget
{
    Q_OBJECT
public:
    explicit BasicInfoItem(QWidget* parent = nullptr);

    void setupUI() override;
    void updateData(const QString& imagePath, const QString& name, const QString& additionalInfo = "") override;

signals:
    void itemClicked();

protected:
    void mousePressEvent(QMouseEvent* event) override;
};


// 消息列表项
/*
 * +------+--------------+
 * |      |   username   |
 * | img  |--------------|
 * |      |   message    |
 * +------+--------------+
 */
class MessageWidget : public BasicInfoItem
{
    Q_OBJECT
public:
    explicit MessageWidget(const QString& imagePath, const QString& name,
                           const QString& message, bool is_me,bool is_photo = false, QWidget* parent = nullptr);

    void setupUI() override;
    void updateData(const QString& imagePath, const QString& name, const QString& additionalInfo = "") override;
    
    static char type;
    int get_height(){return m_calculatedHeight;};
    
    void QQ_model();
    void Wechat_model();
    void night_model();
    
    QString get_message(){return m_name + "说：" + m_messageLabel->text() + '\n';}
    QLabel* get_messageLabel(){return m_messageLabel;}
    
    void add_text(QString content);
    
private:
    QLabel* m_messageLabel = nullptr;
    QVBoxLayout* m_textLayout = nullptr;
    QString m_message;
    bool m_isMe;
    bool m_isPhoto;
    int m_calculatedHeight;
};

#endif // LISTITEMWIDGETS_H
