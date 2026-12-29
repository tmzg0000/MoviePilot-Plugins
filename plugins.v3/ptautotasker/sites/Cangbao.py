from ..base.BaseTask import BaseTask
from ..base.Decorator import task_info
from ..base.NexusPHP import NexusPHP
from ..utils.custom_requests import CustomRequests


class Cangbao(NexusPHP):
    @staticmethod
    def get_site_name():
        return "藏宝阁"

    @staticmethod
    def get_url():
        return "https://cangbao.ge"

    @staticmethod
    def get_site_domain():
        return "cangbao.ge"

    def claim_task(self, task_id: str, rt_method=None):
        return super().claim_task(task_id, lambda response: response.json().get("msg", "未知错误"))


class Tasks(BaseTask):
    def __init__(self, cookie: str):
        super().__init__(Cangbao(cookie))

    @task_info(label="藏宝阁任务领取", hint="领取藏宝阁站点的做种传奇任务")
    def daily_claim_task(self):
        return self.client.claim_task("12")

    @task_info(label="藏宝阁新版签到", hint="使用站点 Cookie 访问签到页，必要时再次访问确认签到结果")
    def attendance(self):
        if not self.client.cookie:
            return self.fail(message="未配置藏宝阁站点 Cookie")
        try:
            for attempt in range(2):
                response = CustomRequests.get(self.client.attendance_url, headers=self.client.headers)
                response.raise_for_status()
                if "今天已经签到过了" in response.text:
                    return self.ok(message="签到成功" if attempt else "今天已经签到过了")
            return self.fail(message="未确认藏宝阁签到结果，请检查 Cookie 或签到页面")
        except Exception as exc:
            return self.fail(message=f"藏宝阁签到请求失败：{exc}")
