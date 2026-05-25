import random
import time


# 定义扑克牌类
class Poker:
    def __init__(self):
        self._colors = ['红桃', '方片', '黑桃', '梅花']  # 花色
        self._values = [i for i in range(2, 11)]  # 2-10
        self._values += ['J', 'Q', 'K', 'A']  # J-A
        self._poker = []
        self._generate_puke()

    def _generate_puke(self):
        """生成扑克牌"""
        for value in self._values:
            for color in self._colors:
                self._poker.append({value: color})  # {值: 花色}

    @property
    def poker(self):
        return self._poker

    @staticmethod
    def is_leopard(pokers):
        """判断牌型是否是豹子"""
        values = list(map(lambda x: x.keys(), pokers))
        if values[0] == values[1] and values[1] == values[2]:
            return '豹子'
        return False

    @staticmethod
    def _func(x):
        weight = {
            'J': 11,
            'Q': 12,
            'K': 13,
            'A': 14
        }
        if x in weight.keys():
            return weight[x]
        return x

    @staticmethod
    def is_straight(pokers):
        """判断牌型是否是顺子"""
        values = list(map(lambda x: list(x.keys())[0], pokers))
        try:
            if sum(values) / 3 in values:  # 平均值在3个之中就可以判断为顺子
                return '顺子'
        except TypeError:  # 异常则证明3张牌中不全是数字
            values = sorted(values, key=Poker._func)  # 排序
            cases = [[10, 'J', 'Q'], ['J', 'Q', 'K'], ['Q', 'K', 'A'], [9, 10, 'J']]
            if values in cases:
                return '顺子'
        return False

    @staticmethod
    def is_same_flower(pokers):
        """判断牌型是否是同花"""
        colors = list(map(lambda x: list(x.values())[0], pokers))
        if colors[0] == colors[1] and colors[1] == colors[2]:
            return '同花'
        return False

    @staticmethod
    def is_straight_flush(pokers):
        """判断牌型是否是同花顺"""
        if Poker.is_straight(pokers) and Poker.is_same_flower(pokers):
            return '同花顺'
        return False

    @staticmethod
    def is_pairs(pokers):
        """判断牌型是否是对子"""
        values = list(map(lambda x: list(x.keys())[0], pokers))
        first = values[0]
        second = values[1]
        third = values[2]
        if first == second or second == third or first == third:
            return '对子'
        return False

    @staticmethod
    def single(pokers):
        """牌型是单张，获取最大点数"""
        values = list(map(lambda x: list(x.keys())[0], pokers))
        values = sorted(values, key=Poker._func)  # 排序

        return values[-1]


# 定义玩家类
class Player:
    def __init__(self, name):
        self.name = name
        # self.count = 0  # 胜场
        self.pokers = []  # 抽到的3张牌
        self.pokers_type = ''  # 牌型
        self.pokers_value = -1  # 牌型对应的值，用来判断大小


# 定义游戏类
class Game:
    def __init__(self, players):
        self.players = [Player(name) for name in players]  # 生成玩家
        amount_poker = Poker()
        self.poker = amount_poker.poker  # 生成扑克牌

    def _start(self):
        self._licensing()
        self._judge_players_pokers_type()

    def _licensing(self):
        """为玩家发牌"""
        for player in self.players:
            for _ in range(3):
                poker = random.choice(self.poker)
                player.pokers.append(poker)
                self.poker.remove(poker)

    def _judge_players_pokers_type(self):
        """判断每个玩家的牌型"""
        poker_type_weight = {  # 牌型对应的权重
            '豹子': 600,
            '同花顺': 500,
            '同花': 400,
            '顺子': 300,
            '对子': 200,
            '单张': -1
        }
        for player in self.players:
            pokers = player.pokers
            results = [Poker.is_leopard(pokers), Poker.is_straight_flush(pokers), Poker.is_same_flower(pokers),
                       Poker.is_straight(pokers), Poker.is_pairs(pokers)]
            result = list(filter(lambda x: x, results))  # 过滤False
            # 为对象属性赋值
            player.pokers_type = '单张' if not result else list(result)[0]
            player.pokers_value = poker_type_weight[player.pokers_type]

    def _get_winner(self):
        """获取获胜者"""
        max_value_player = sorted(self.players, key=lambda x: x.pokers_value)[-1]  # 获取最大点数对应的玩家
        same_values_players = list(filter(lambda x: x.pokers_value == max_value_player.pokers_value, self.players))
        # 长度大于1说明还有选手有相同的牌型，再次判断单张的大小
        if len(same_values_players) > 1:
            return self._process_same_type(max_value_player, same_values_players)
        return max_value_player

    @staticmethod
    def _process_same_type(max_value_player, same_values_players):
        """处理相同的牌型"""
        weight = {
            'J': 11,
            'Q': 12,
            'K': 13,
            'A': 14
        }
        _max_value_player = max_value_player
        for player in same_values_players:
            one = Poker.single(player.pokers)  # 获取三张牌中点数最大的一张
            two = Poker.single(_max_value_player.pokers)  # 获取三张牌中点数最大的一张
            # 判断是否属于属于字母
            if one in weight.keys():
                one = weight[one]
            if two in weight.keys():
                two = weight[two]
            if one > two:
                _max_value_player = player
        return _max_value_player

    def start(self):
        """开始游戏"""
        print('<--------炸金花-------->')
        print('系统发牌中，请耐心等待>>>')
        time.sleep(2)
        self._start()
        print('发牌完毕，下面公布每个玩家对应的牌和牌型：')
        time.sleep(1)
        for player in self.players:
            print(f'{player.name}的牌为：{player.pokers}，牌型为：{player.pokers_type}')

        winner = self._get_winner()
        print(f'恭喜 {winner.name} 获胜！')


if __name__ == '__main__':
    game = Game(['张三', '李四', '王麻子', '郭德纲', '宋小宝'])
    game.start()
