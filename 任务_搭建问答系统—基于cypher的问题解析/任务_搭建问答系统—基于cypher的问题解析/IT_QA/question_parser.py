class QuestionPaser:
    '''构建实体节点'''
    def build_entitydict(self, args):
        entity_dict = {}
        for arg, types in args.items():
            for type in types:
                if type not in entity_dict:
                    entity_dict[type] = [arg]
                else:
                    entity_dict[type].append(arg)
        return entity_dict
    
    '''针对不同的问题，分开进行处理'''
    def sql_transfer(self, question_type, entities):
        if not entities:
            return []
        # 查询语句
        sql = []
       
        #  查询算法缺点                
        if question_type == 'algorithm_shortcoming':
            sql = ["MATCH (m:Algorithm) where m.name = '{0}' return m.name, m.shortcoming".format(i) for i in entities]
       
        # 查询算法优点
        elif question_type == 'algorithm_advantage':
            sql = ["MATCH (m:Algorithm) where m.name = '{0}' return m.name, m.advantage".format(i) for i in entities]
           
        # 查询算法原理     
        elif question_type == 'algorithm_principle':
            sql = ["MATCH (m:Algorithm) where m.name = '{0}' return m.name, m.principle".format(i) for i in entities]
                                
        # 查询算法的提出者
        elif question_type == 'algorithm_proposer':
            sql = ["MATCH (m:Algorithm)-[r:has_proposer]->(n:Proposer) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]
                      
        # 查询算法的提出时间
        elif question_type == 'algorithm_proposal_time':
            sql = ["MATCH (m:Algorithm)-[r:has_proposal_time]->(n:Proposal_time) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]  
            
        # 查询算法属于什么课程
        elif question_type == 'algorithm_course':
            sql = ["MATCH (m:Algorithm)-[r:belong_to_course]->(n:Course) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]
       
        # 查询算法的作用
        elif question_type == 'algorithm_effect':
            sql = ["MATCH (m:Algorithm)-[r:has_effect]->(n:Effect) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]
           
        # 查询算法的应用
        elif question_type == 'algorithm_application':
            sql = ["MATCH (m:Algorithm)-[r:has_application]->(n:Application) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]
        return sql
    
    
    '''解析主函数'''
    def parser_main(self, res_classify):
        args = res_classify['args']
        entity_dict = self.build_entitydict(args)#调用上方定义的方法 返回问句中实体类型及其对应的实体关键词
        question_types = res_classify['question_types']#返回问题类型
        sqls = []#用来保存最终的cypher查询语句
        for question_type in question_types: #遍历所有的问题类型
            sql_ = {}
            sql_['question_type'] = question_type
            sql = []
              
            if question_type == 'algorithm_shortcoming':#判断问题类型
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))#返回对应的cypher查询语句
                 
            elif question_type == 'algorithm_advantage':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
                               
            elif question_type == 'algorithm_principle':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
                     
            elif question_type == 'algorithm_proposer':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
               
            elif question_type == 'algorithm_proposal_time':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
               
            elif question_type == 'algorithm_course':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
               
            elif question_type == 'algorithm_effect':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
               
            elif question_type == 'algorithm_application':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
                 
            if sql:
                sql_['sql'] = sql
                sqls.append(sql_)
        return sqls
    
    
if __name__ == '__main__':
    handler = QuestionPaser()#实例化对象
    data={'args': {'支持向量机': ['algorithm']}, 'question_types': ['algorithm_principle']}# “基于特征词的意图识别”阶段的输出结果
    res=handler.parser_main(data)#解析数据  返回cypher查询语句
    print(res)
    