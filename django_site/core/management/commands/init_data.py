import datetime
from decimal import Decimal
from django.core.management.base import BaseCommand
from core.models import CompanyInfo, ServiceItem, News
from users.models import SiteUser
from activities.models import Activity


class Command(BaseCommand):
    help = '初始化模拟数据'

    def handle(self, *args, **options):
        self.stdout.write('正在初始化数据...')

        # 公司信息
        CompanyInfo.objects.all().delete()
        CompanyInfo.objects.create(
            name='安稳科技有限公司',
            intro='我们专注云原生与AIOps落地，用工程能力为客户创造长期价值。安稳科技成立于2018年，总部位于广州，在上海、北京设有分支机构。公司拥有超过200名技术专家，服务覆盖金融、制造、零售等多个行业，累计服务客户超过500家。'
        )
        self.stdout.write(self.style.SUCCESS('  公司信息已创建'))

        # 服务项目 (6项)
        ServiceItem.objects.all().delete()
        services = [
            ('云原生改造', '容器化、服务网格、可观测与高可用。帮助企业实现应用的容器化部署，构建微服务架构，提升系统弹性和可维护性。', 'bi-cloud-arrow-up', 1),
            ('成本治理', 'FinOps 体系与资源优化。建立全面的云成本管理体系，通过智能分析和自动化优化，帮助企业降低30%以上的云支出。', 'bi-cash-coin', 2),
            ('AIOps 落地', '异常检测、日志智能检索、根因定位。利用机器学习算法实现IT运维的智能化，大幅缩短故障定位和修复时间。', 'bi-cpu', 3),
            ('DevOps 咨询', 'CI/CD 流程优化与研发效能提升。为企业量身定制DevOps转型方案，打通开发、测试、部署全流程，提升交付效率。', 'bi-arrow-repeat', 4),
            ('安全合规', '云安全架构设计与合规审计。提供等保合规、数据安全、身份管理等全方位安全解决方案，保障企业数字资产安全。', 'bi-shield-check', 5),
            ('培训认证', '云原生技术培训与认证服务。提供CKA/CKAD等认证培训课程，已累计培养超过2000名云原生技术人才。', 'bi-mortarboard', 6),
        ]
        for title, desc, icon, order in services:
            ServiceItem.objects.create(title=title, description=desc, icon_class=icon, order=order)
        self.stdout.write(self.style.SUCCESS('  6个服务项目已创建'))

        # 新闻 (8条)
        News.objects.all().delete()
        today = datetime.date.today()
        news_data = [
            ('观测平台 V2.0 正式上线', '我们正式发布观测平台 V2.0 版本，全面支持 OpenTelemetry 协议，新增智能告警、链路追踪、日志关联分析等核心功能。新版本在性能方面提升了50%，支持每秒百万级数据采集，为企业提供更强大的可观测性解决方案。', today - datetime.timedelta(days=2)),
            ('与知名高校达成产学研合作', '安稳科技与华南理工大学计算机学院正式签署战略合作协议，双方将在云原生技术研究、AIOps算法创新、人才培养等方面开展深度合作。首期合作项目聚焦于基于大模型的智能运维系统研发。', today - datetime.timedelta(days=10)),
            ('获得卓越架构实施认证', '在2025年度云厂商技术生态评审中，安稳科技凭借在云原生架构领域的深厚积累和卓越实施能力，荣获"卓越架构实施合作伙伴"认证，成为华南地区首家获此殊荣的技术服务商。', today - datetime.timedelta(days=20)),
            ('发布云原生最佳实践白皮书', '安稳科技正式发布《企业云原生转型最佳实践白皮书》，总结了50+企业的云原生落地经验，涵盖架构设计、迁移策略、运维体系、安全治理等核心主题，为行业提供了系统化的参考指南。', today - datetime.timedelta(days=35)),
            ('年度技术大会成功举办', '安稳科技2025年度技术大会在广州成功举办，汇聚500+技术专家共同探讨云原生、AIOps、FinOps等前沿技术趋势。大会发布了多项技术成果，并启动了开源社区共建计划。', today - datetime.timedelta(days=50)),
            ('加入云原生计算基金会', '安稳科技正式成为CNCF（云原生计算基金会）银级会员，将积极参与Kubernetes、Prometheus等开源项目的贡献和推广，推动云原生技术在中国企业的普及和应用。', today - datetime.timedelta(days=65)),
            ('完成B轮融资', '安稳科技宣布完成B轮2亿元融资，由知名投资机构领投。本轮融资将主要用于AIOps产品研发、市场拓展和团队建设，加速公司在智能运维领域的战略布局。', today - datetime.timedelta(days=80)),
            ('荣获年度最佳技术服务商奖', '在2024年度中国IT服务创新大会上，安稳科技凭借在云原生技术服务领域的创新实践和客户口碑，荣获"年度最佳技术服务商"大奖。', today - datetime.timedelta(days=100)),
        ]
        for title, content, date in news_data:
            News.objects.create(title=title, content=content, date=date)
        self.stdout.write(self.style.SUCCESS('  8条新闻已创建'))

        # 用户 (5个)
        SiteUser.objects.all().delete()
        users_data = [
            ('zhangsan', 'zhangsan@example.com', 'password123'),
            ('lisi', 'lisi@example.com', 'password123'),
            ('wangwu', 'wangwu@example.com', 'password123'),
            ('zhaoliu', 'zhaoliu@example.com', 'password123'),
            ('sunqi', 'sunqi@example.com', 'password123'),
        ]
        for username, email, password in users_data:
            SiteUser.objects.create(username=username, email=email, password=password)
        self.stdout.write(self.style.SUCCESS('  5个用户已创建'))

        # 活动 (6个)
        Activity.objects.all().delete()
        now = datetime.datetime.now()
        activities_data = [
            ('2025云原生技术峰会', '汇聚行业顶尖技术专家，分享云原生最新实践经验。议题涵盖Kubernetes最佳实践、Service Mesh落地经验、云原生安全等热门话题。', now + datetime.timedelta(days=30), now + datetime.timedelta(days=31), Decimal('150000.00'), '广州天河区国际会议中心', '张伟'),
            ('FinOps实践工作坊', '为期两天的FinOps深度培训，结合真实案例讲解云成本优化方法论和工具实践。参与者将获得FinOps Foundation认证考试的优先报名资格。', now + datetime.timedelta(days=15), now + datetime.timedelta(days=17), Decimal('50000.00'), '上海浦东新区创新中心', '李娜'),
            ('开源社区贡献者日', '面向社区开发者的技术交流活动，邀请Kubernetes、Prometheus等项目的核心贡献者分享经验，并现场指导新贡献者提交第一个PR。', now - datetime.timedelta(days=5), now - datetime.timedelta(days=4), Decimal('30000.00'), '北京海淀区中关村软件园', '王强'),
            ('AIOps算法挑战赛', '面向全国高校和企业的AIOps算法竞赛，围绕异常检测、根因分析、容量预测等场景，设置总计50万元奖金池。', now - datetime.timedelta(days=2), now + datetime.timedelta(days=28), Decimal('500000.00'), '线上', '赵敏'),
            ('企业数字化转型沙龙', '邀请制造业、金融业、零售业CIO分享数字化转型的实战经验，探讨云原生技术如何赋能传统企业的业务创新和效率提升。', now - datetime.timedelta(days=30), now - datetime.timedelta(days=30) + datetime.timedelta(hours=4), Decimal('20000.00'), '广州番禺区万达广场', '孙丽'),
            ('新员工技术培训营', '为期一周的新员工技术入职培训，涵盖公司技术栈、开发规范、DevOps流程、云原生基础等内容，帮助新同事快速融入团队。', now + datetime.timedelta(days=7), now + datetime.timedelta(days=14), Decimal('15000.00'), '广州天河区安稳科技总部', '陈刚'),
        ]
        for name, content, start, end, budget, location, organizer in activities_data:
            Activity.objects.create(
                name=name, content=content,
                start_time=start, end_time=end,
                budget=budget, location=location, organizer=organizer
            )
        self.stdout.write(self.style.SUCCESS('  6个活动已创建'))

        self.stdout.write(self.style.SUCCESS('所有模拟数据初始化完成!'))
