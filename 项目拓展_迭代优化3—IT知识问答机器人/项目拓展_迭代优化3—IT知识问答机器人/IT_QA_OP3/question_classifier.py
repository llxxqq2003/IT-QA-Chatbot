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
        self.common_name_path = os.path.join(cur_dir, 'dict/common_name.txt')
        # 加载特征词
        self.algorithm_wds= [i.strip() for i in open(self.algorithm_path) if i.strip()]
        self.course_wds= [i.strip() for i in open(self.course_path) if i.strip()]
        self.proposer_wds= [i.strip() for i in open(self.proposer_path) if i.strip()]
        self.proposal_time_wds= [i.strip() for i in open(self.proposal_time_path) if i.strip()]
        self.application_wds= [i.strip() for i in open(self.application_path) if i.strip()]
        self.effect_wds= [i.strip() for i in open(self.effect_path) if i.strip()]
        self.common_name_wds= [i.strip() for i in open(self.common_name_path) if i.strip()]
        self.region_words = set(self.algorithm_wds+self.course_wds+self.proposer_wds+self.proposal_time_wds+self.application_wds+self.effect_wds+self.common_name_wds)
        # 构造领域actree  用来进行ac自动机提取关键词
        self.region_tree = self.build_actree(list(self.region_words))
        # 构建词典
        self.wdtype_dict = self.build_wdtype_dict()
        # 问句疑问词 用来判断问题类型
        self.proposer_qwds = ['是谁提出的','由谁提出','谁提出','提出者','提出者是谁','作者','是谁']
        self.principle_qwds = ['原理', '什么是', '讲一下']
        self.proposal_time_qwds = ['时间', '什么时候', '哪一年','年','啥时候']
        self.course_qwds = ['课程','属于','课']
        self.shortcoming_qwds = ['有什么缺点', '缺点','缺点是什么','劣势','坏处']
        self.advantage_qwds = ['有什么优点', '优点','优点是什么','优势','好处']
        self.effect_qwds = ['作用','能做什么','可以用于','有啥用','有什么用','能用来','能干啥','可用于']
        self.application_qwds = ['应用', '哪些领域', '应用到','领域']
        self.name_qwds = ['中文名']
        self.relation_qwds = ['关系','相同','联系'] # ******查询两个算法联系的问句疑问词******
        self.difference_qwds = ['区别','比较一下','不同'] # ******查询两个算法区别的问句疑问词******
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
            if wd in self.common_name_wds: # ******添加******
                wd_dict[wd].append('common_name')    # ******添加******
               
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
   
    '''基于特征词进行分类'''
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
        # 查询算法的缺点
        if self.check_words(self.shortcoming_qwds, question):
            if 'algorithm' in types:
                question_type = 'algorithm_shortcoming'
                question_types.append(question_type)
               
         # 查询算法的优点       
        if self.check_words(self.advantage_qwds, question):
            if 'algorithm' in types:
                question_type = 'algorithm_advantage'
                question_types.append(question_type)     
      
        # 查询算法的原理        
        if self.check_words(self.principle_qwds, question):
            if 'algorithm' in types:
                question_type = 'algorithm_principle'
                question_types.append(question_type)
                
        # 查询算法的提出者
        if self.check_words(self.proposer_qwds, question) and ('algorithm' in types):
            question_type = 'algorithm_proposer'
            question_types.append(question_type)
           
        # 查询算法的提出时间
        if self.check_words(self.proposal_time_qwds, question) and ('algorithm' in types):
            question_type = 'algorithm_proposal_time'
            question_types.append(question_type)        
       
        # 查询算法属于什么课程
        if self.check_words(self.course_qwds, question) and ('algorithm' in types):
            question_type = 'algorithm_course'
            question_types.append(question_type)
           
        # 查询算法有什么作用
        if self.check_words(self.effect_qwds, question) and 'algorithm' in types:
            question_type = 'algorithm_effect'
            question_types.append(question_type)
           
        # 查询算法在哪些领域有应用
        if self.check_words(self.application_qwds, question) and 'algorithm' in types:
            question_type = 'algorithm_application'
            question_types.append(question_type)
                      
        #通过common_name查询                            
        # 查找算法的缺点           
        if self.check_words(self.shortcoming_qwds, question):                    # ******通过common_name查询算法缺点******
            if 'common_name' in types:
                question_type = 'common_name_shortcoming'
                question_types.append(question_type)
               
        #查询算法的优点        
        if self.check_words(self.advantage_qwds, question):                       # ******通过common_name查询算法优点******
            if 'common_name' in types:
                question_type = 'common_name_advantage'
                question_types.append(question_type)
           
        #查询算法的原理        
        if self.check_words(self.principle_qwds, question):                      # ******通过common_name查询算法原理******
            if 'common_name' in types:
                question_type = 'common_name_principle'
                question_types.append(question_type)
               
        # 查询算法的中文名称
        if self.check_words(self.name_qwds, question) and ('common_name' in types): # ******通过common_name查询算法name******
            question_type = 'common_name_algorithm'
            question_types.append(question_type)                
                      
        # 查询算法的提出者
        if self.check_words(self.proposer_qwds, question) and ('common_name' in types): # ******通过common_name查询算法提出者******
            question_type = 'common_name_proposer'
            question_types.append(question_type)
           
        # 查询算法的提出时间
        if self.check_words(self.proposal_time_qwds, question) and ('common_name' in types):# *****通过common_name查询算法提出时间*****
            question_type = 'common_name_proposal_time'
            question_types.append(question_type)        
       
        # 查询算法属于什么课程
        if self.check_words(self.course_qwds, question) and ('common_name' in types):# ******通过common_name查询算法所属课程******
            question_type = 'common_name_course'
            question_types.append(question_type)
        # 查询算法有什么作用
        if self.check_words(self.effect_qwds, question) and 'common_name' in types: # ******通过common_name查询算法作用******
            question_type = 'common_name_effect'
            question_types.append(question_type)
           
        # 查询算法在什么领域有应用
        if self.check_words(self.application_qwds, question) and 'common_name' in types:# ******通过common_name查询算法的应用领域******
            question_type = 'common_name_application'
            question_types.append(question_type)    
    
       #已知提出者查询算法
        if self.check_words(self.proposer_wds, question) and 'proposer' in types: # ******已知提出者查询算法******
            question_type = 'proposer_algorithm'
            question_types.append(question_type)    
      
        #已知提出时间查询算法    
        if self.check_words(self.proposal_time_wds, question) and 'proposal_time' in types: # ******已知提出时间查询算法******
            question_type = 'proposal_time_algorithm'
            question_types.append(question_type)    
           
        #已知课程查询算法
        if self.check_words(self.course_qwds, question) and 'course' in types: # ******已知课程查询算法******
            question_type = 'course_algorithm'
            question_types.append(question_type)        
           
        #已知应用查询算法
        if self.check_words(self.application_qwds , question) and 'application' in types: # ******已知应用查询算法******
            question_type = 'application_algorithm'
            question_types.append(question_type)               
           
        #已知作用查询算法
        if self.check_words(self.effect_wds, question) and 'effect' in types: # ******已知作用查询算法******
            question_type = 'effect_algorithm'
            question_types.append(question_type)  

        # 查询两个算法之间的联系
        if self.check_words(self.relation_qwds, question) and 'algorithm' in types and 'common_name' not in types:
            question_type = 'algorithm_relation'
            question_types.append(question_type)  
           
        # 查询两个算法之间的区别
        if self.check_words(self.difference_qwds, question) and 'algorithm' in types and 'common_name' not in types:
            question_type = 'algorithm_difference'
            question_types.append(question_type)  
           
           
        # 使用common_name查询两个算法之间的联系
        if self.check_words(self.relation_qwds, question) and 'common_name' in types and 'algorithm' not in types:
            question_type = 'common_name_relation'
            question_types.append(question_type) 
           
        # 使用common_name查询两个算法之间的区别
        if self.check_words(self.difference_qwds, question) and 'common_name' in types and 'algorithm' not in types:
            question_type = 'common_name_difference'
            question_types.append(question_type) 
           
        # 使用common_name和算法名称查询两个算法之间的联系
        if self.check_words(self.relation_qwds, question) and 'common_name' in types and 'algorithm' in types:
            question_type = 'algorithm_common_name_relation'
            question_types.append(question_type) 
           
        # 使用common_name和算法名称查询两个算法之间的区别
        if self.check_words(self.difference_qwds, question) and 'common_name' in types and 'algorithm' in types:
            question_type = 'algorithm_common_name_difference'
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
    question_lower = question.lower()                                  # ******将问句中的大写字母转换成小写****** 
    data = handler.classify(question_lower)#进行分类并返回结果
    print(data)#打印结果