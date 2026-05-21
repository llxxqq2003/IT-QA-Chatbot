import os
import json
from py2neo import Graph, Node
from tqdm import tqdm

class ITGraph:
    def __init__(self):
        cur_dir = '/'.join(os.path.abspath(__file__).split('/')[:-1])  # 获取当前目录
        self.data_path = os.path.join(cur_dir, 'data/AI.txt')  # 拼接数据文件路径
        self.g = Graph(
           'bolt://localhost:7687',  # 数据库的访问方式 地址和开放端口
           user="neo4j",  # 数据库user name，如果没有更改过，是neo4j
           password="123456")  # 数据库密码
        
        
    def read_nodes(self):
        # 共７类节点
        algorithms = []  # 算法
        proposers = [] # 提出者
        proposal_times = [] #提出时间
        courses = []  # 课程
        effects = []  # 作用
        applications = []  # 应用领域
        common_names = [] #算法简称
        algorithm_infos = []  # 算法信息

        # 构建节点实体关系
        rels_proposer = []  # 算法－提出者关系
        rels_course = []  # 算法——课程关系
        rels_time = []  # 算法——提出时间关系
        rels_effect = []  # 算法——作用关系
        rels_application = []  # 算法——应用领域关系
        
        #增加算法简称与其他实体节点的关系
        rels_cn_algorithm = [] # 算法——common_name关系
        rels_cn_proposer = [] #common_name——原理关系
        rels_cn_time = [] #common_name——课程关系
        rels_cn_course = [] #common_name——特性关系
        rels_cn_effect = [] #common_name——作用关系
        rels_cn_application = [] #common_name——应用关系
        
        
        for data in tqdm(open(self.data_path)):  # 打开数据,并返回迭代器 遍历每一行json字符串
            algorithm_dict = {}
            data_json = json.loads(data)  # 解析json字符串  提取一条算法信息
            algorithm = data_json['name']  # 提取算法中文名称
            algorithm_dict['name'] = algorithm
            algorithms.append(algorithm)  # 添加algorithms类型节点到列表
                 
            # 保存algorithms类型节点的属性,方便后续存入数据库
            algorithm_dict['shortcoming'] = ''
            algorithm_dict['advantage'] = ''
            algorithm_dict['principle'] = ''
            
            for name in ['shortcoming','advantage','principle']:  # 遍历简单属性
                if name in data_json:  # 判断简单属性是否存在于算法信息中
                    algorithm_dict[name] = data_json[name]  # 若存在 就保存
                    
            if 'common_name' in data_json:  # 判断算法信息中是否有common_name
                common_names += data_json['common_name']  # 保存common_name节点
                for common_name in data_json['common_name']:
                    rels_cn_algorithm.append([algorithm, common_name])  # 保存“算法--common_name”关系         

            if 'proposer' in data_json:  # 判断算法信息中是否有proposer
                proposers += data_json['proposer']  # 保存proposer节点
                for proposer in data_json['proposer']:
                    rels_proposer.append([algorithm, proposer])  # 保存“算法--提出者”关系
                    for common_name in data_json['common_name']:
                        rels_cn_proposer.append([common_name, proposer])  # 保存“common_name--提出者”关系

            if 'proposal_time' in data_json:  # 判断算法信息中是否有proposer
                proposal_times += data_json['proposal_time']  # 保存proposer节点
                for proposal_time in data_json['proposal_time']:
                    rels_time.append([algorithm, proposal_time])  # 保存“算法--提出时间”关系
                    for common_name in data_json['common_name']:
                        rels_cn_time.append([common_name, proposal_time])  # 保存“common_name--提出时间”关系

            if 'course' in data_json:  # 判断算法信息中是否有course
                courses += data_json['course']  # 保存course节点
                for course in data_json['course']:
                    rels_course.append([algorithm, course])  # 保存“算法--课程”关系
                    for common_name in data_json['common_name']:
                        rels_cn_course.append([common_name, course])  # 保存“common_name--课程”关系
                                  
            if 'effect' in data_json:  # 判断算法信息中是否有effect
                effects += data_json['effect']  # 保存effect节点
                for effect in data_json['effect']:
                    rels_effect.append([algorithm, effect])  # 保存“算法--作用”关系
                    for common_name in data_json['common_name']:
                        rels_cn_effect.append([common_name, effect]) # 保存“common_name--作用”关系

            if 'application' in data_json:  # 判断疾病信息中是否有application
                applications += data_json['application']  # 保存application节点
                for application in data_json['application']:
                    rels_application.append([algorithm, application])  # 保存“算法--应用”关系
                    for common_name in data_json['common_name']:
                        rels_cn_application.append([common_name, application]) # 保存“common_name--应用”关系
                    
            algorithm_infos.append(algorithm_dict)
        return set(algorithms), set(proposers), set(proposal_times), set(courses), set(effects), set(applications),set(common_names),algorithm_infos, \
           rels_proposer,rels_time, rels_course, rels_effect, rels_application,rels_cn_algorithm,rels_cn_proposer,rels_cn_time,rels_cn_course,\
        rels_cn_effect,rels_cn_application
    
    '''建立节点'''
    def create_node(self, label, nodes):
        for node_name in tqdm(nodes):
            node = Node(label, name=node_name)  # 建立节点对象
            self.g.create(node)  # 节点存入数据库
    '''创建知识图谱中心算法的节点'''
    def create_algorithm_nodes(self, algorithm_infos):
        for algorithm_dict in tqdm(algorithm_infos):
            node = Node("Algorithm",
                        name=algorithm_dict['name'],
                       shortcoming=algorithm_dict['shortcoming'],
                       advantage=algorithm_dict['advantage'],
                       principle=algorithm_dict['principle'])  # 建立节点对象 并指定属性值
            self.g.create(node)  # 存储节点到neo4j数据库
    '''创建知识图谱实体节点类型schema'''
    def create_graphnodes(self):
        data = self.read_nodes()
        self.create_algorithm_nodes(data[7])  # algorithm_infos下标为7
        self.create_node('Proposer', data[1])  # proposers下标为1
        self.create_node('Proposal_time', data[2])
        self.create_node('Course', data[3])
        self.create_node('Effect', data[4])
        self.create_node('Application', data[5])
        self.create_node('Common_name', data[6])
        
        
        '''创建实体关联边'''
    def create_relationship(self, start_node, end_node, edges, rel_type, rel_name):
        # 去重处理  保证不创建重复的关系
        set_edges = []
        for edge in tqdm(edges):  # 遍历所有关系边
            set_edges.append('###'.join(edge))  # 将每个关系边起始节点name和终止节点name拼接成字符串
        for edge in tqdm(set(set_edges)):  # 遍历去重后的关系边
            p, q = edge.split('###')  # 分割成起始节点name和终止节点name

            # 创建cypher语句  查询起始节点和终止节点并创建关系
            query = "match(p:%s),(q:%s) where p.name='%s'and q.name='%s' create (p)-[rel:%s{name:'%s'}]->(q)" % (
                start_node, end_node, p, q, rel_type, rel_name)
            try:  # 尝试执行语句  处理异常
                self.g.run(query)  # 执行语句
            except Exception as e:  # 报错的话打印错误信息
                print(e)

    '''创建实体关系边'''
    def create_graphrels(self):
        data = self.read_nodes()
        # 调用create_relationship方法，指定其实节点类型，终止节点类型，该类型所有关系边数据，关系类型，关系name属性
        # rels_proposer在data中下标为8  后续的其他类型关系边以此类推
        self.create_relationship('Algorithm', 'Proposer', data[8], 'has_proposer', '算法提出者')
        self.create_relationship('Algorithm', 'Proposal_time', data[9], 'has_proposal_time', '算法提出时间')
        self.create_relationship('Algorithm', 'Course', data[10], 'belong_to_course', '所属课程')
        self.create_relationship('Algorithm', 'Effect', data[11], 'has_effect', '算法作用')
        self.create_relationship('Algorithm', 'Application', data[12], 'has_application', '算法应用')
        self.create_relationship('Algorithm', 'Common_name', data[13], 'has_common_name', '算法简称')
        
        self.create_relationship('Common_name', 'Proposer', data[14], 'has_cn_proposer', '算法提出者_简称')
        self.create_relationship('Common_name', 'Proposal_time', data[15], 'has_cn_proposal_time', '算法提出时间_简称')
        self.create_relationship('Common_name', 'Course', data[16], 'belong_to_course_cn', '所属课程_简称')
        self.create_relationship('Common_name', 'Effect', data[17], 'has_cn_effect', '算法作用_简称')
        self.create_relationship('Common_name', 'Application', data[18], 'has_cn_application', '算法应用_简称')
        
        
if __name__ == '__main__':
    handler = ITGraph()  # 实例化对象
    handler.create_graphnodes()  # 调用存储节点方法  实现节点的存储
    handler.create_graphrels()  # 调用存储关系边的方法 实现关系边存储