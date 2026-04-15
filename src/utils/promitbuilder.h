#ifndef PROMITBUILDER_H
#define PROMITBUILDER_H

#include <QObject>

class PromitBuilder : public QObject
{
    Q_OBJECT
public:
    explicit PromitBuilder(QObject *parent = nullptr);

signals:
};

#endif // PROMITBUILDER_H