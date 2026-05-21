import os
import ahocorasick
class QuestionClassifier:
    def __init__(self):
        cur_dir = '/'.join(os.path.abspath(__file__).split('/')[:-1])
        #　特征词路径
        self.algorithm_path = os.path.join(cur_dir, 'dict/algorithm.txt')
        self.course_path = os.path.join(cur_dir, 'dict/course.txt')
        self.proposer_path = os.path.join(cur_dir, 'dict/proposer.txt')
        self.proposal_time_path = os.path.join(cur_dir, 'dict/proposal_time.txt')
        self.application_path = os.path.join(cur_dir, 'dict/application.txt')
        self.effect_path = os.path.join(cur_dir, 'dict/effect.txt')
        # 加载特征词
        self.algorithm_wds= [i.strip() for i in open(self.algorithm_path) if i.strip()]
        self.course_wds= [i.strip() for i in open(self.course_path) if i.strip()]
        self.proposer_wds= [i.strip() for i in open(self.proposer_path) if i.strip()]
        self.proposal_time_wds= [i.strip() for i in open(self.proposal_time_path) if i.strip()]
        self.application_wds= [i.strip() for i in open(self.application_path) if i.strip()]
        self.effect_wds= [i.strip() for i in open(self.effect_path) if i.strip()]
        self.region_words = set(self.algorithm_wds+self.course_wds+self.proposer_wds+self.proposal_time_wds+self.application_wds+self.effect_wds)
        # 构造领域actree  用来进行ac自动机提取关键词
        self.region_tree = self.build_actree(list(self.region_words))
        # 构建词典
        self.wdtype_dict = self.build_wdtype_dict()
        # 问句疑问词 用来判断问题类型
        self.proposer_qwds = ['是谁提出的','由谁提出','谁提出','提出者','提出者是谁','作者','是谁']
        self.principle_qwds = ['原理', '什么是', '讲一下']
        self.proposal_time_qwds = ['时间', '什么时候', '哪一年']
        self.course_qwds = ['课程','属于','课']
        self.shortcoming_qwds = ['有什么缺点', '缺点','缺点是什么']
        self.advantage_qwds = ['有什么优点', '优点','优点是什么']
        self.effect_qwds = ['作用','能做什么','可以用于']
        self.application_qwds = ['应用', '哪些领域', '应用到']
        print('model init finished ......')

        return
    
    '''构造词对应的类型'''
    def build_wdtype_dict(self):
        wd_dict = dict()
        for wd in self.region_words:
            wd_dict[wd] = []
            if wd in self.algorithm_wds:
                wd_dict[wd].append('algorithm')
            if wd in self.course_wds:
                wd_dict[wd].append('course')
            if wd in self.proposer_wds:
                wd_dict[wd].append('proposer')
            if wd in self.proposal_time_wds:
                wd_dict[wd].append('proposal_time')                
            if wd in self.application_wds:
                wd_dict[wd].append('application')                                
            if wd in self.effect_wds:
                wd_dict[wd].append('effect')                
               
        return wd_dict   
    
    
    '''构造actree，加速过滤'''
    def build_actree(self, wordlist):
        actree = ahocorasick.Automaton()
        for index, word in enumerate(wordlist):
            actree.add_word(word, (index, word))
        actree.make_automaton()
        return actree
    
    '''问句过滤'''
    def check_algorithm(self, question):
        """
        可实现自动批量匹配字符串的作用，即可一次返回该条字符串中命中的所有关键词
        :param question:
        :return:
        """
        region_wds = []
        for i in self.region_tree.iter(question):
            wd = i[1][1]
            region_wds.append(wd)
        stop_wds = []
        for wd1 in region_wds:
            for wd2 in region_wds:
                if wd1 in wd2 and wd1 != wd2:
                    stop_wds.append(wd1)
        final_wds = [i for i in region_wds if i not in stop_wds]
        final_dict = {i:self.wdtype_dict.get(i) for i in final_wds}
        return final_dict   
    
    
    '''检查问句中是否含有某类问句疑问词'''
    def check_words(self, wds, sent):
        for wd in wds:
            if wd in sent:
                return True
        return False   
    
    '''分类主函数'''
    def classify(self, question):
        data = {} #定义保存返回结果的字典
        algorithm_dict = self.check_algorithm(question)#ac自动机提取question中的关键词
        if not algorithm_dict: #如果没有提取到关键词，函数结束，返回空字典
            return {}
        data['args'] = algorithm_dict#保存关键词
        #收集问句当中所涉及到的实体类型
        types = []
        for type_ in algorithm_dict.values():
            types += type_
            
            
        question_types = []
                 
       # 查找算法的属性    
       # 查找算法的缺点    
        if self.check_words(self.shortcoming_qwds, question):
            if 'algorithm' in types:
                question_type = 'algorithm_shortcoming'
                question_types.append(question_type)
               
        # 查找算法的优点        
        if self.check_words(self.advantage_qwds, question):
            if 'algorithm' in types:
                question_type = 'algorithm_advantage'
                question_types.append(question_type)
                
        # 查找算法的原理
        if self.check_words(self.principle_qwds, question):
            if 'algorithm' in types:
                question_type = 'algorithm_principle'
                question_types.append(question_type)
        
        # 查找算法的提出者
        if self.check_words(self.proposer_qwds, question) and ('algorithm' in types):
            question_type = 'algorithm_proposer'
            question_types.append(question_type)
           
        # 查找算法的提出时间
        if self.check_words(self.proposal_time_qwds, question) and ('algorithm' in types):
            question_type = 'algorithm_proposal_time'
            question_types.append(question_type)        
       
        # 查找算法所属课程
        if self.check_words(self.course_qwds, question) and ('algorithm' in types):
            question_type = 'algorithm_course'
            question_types.append(question_type)
        # 查找算法的作用
        if self.check_words(self.effect_qwds, question) and 'algorithm' in types:
            question_type = 'algorithm_effect'
            question_types.append(question_type)
        # 查找算法的应用
        if self.check_words(self.application_qwds, question) and 'algorithm' in types:
            question_type = 'algorithm_application'
            question_types.append(question_type)
           
        # 若没有查到相关的外部查询信息，那么则将该算法的原理返回
        if question_types == [] and 'algorithm' in types:
            question_types = ['algorithm_principle']
        # 将多个分类结果进行合并处理，组装成一个字典
        data['question_types'] = question_types
        return data
    
    
if __name__ == '__main__':
    handler = QuestionClassifier()#定义对象
    question = input('input an question:')#接收用户输入的问题
    data = handler.classify(question)#进行分类并返回结果
    print(data)#打印结果    