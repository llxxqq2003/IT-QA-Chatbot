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
           
        # 查询算法缺点                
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
               
        # ******通过common_name查询算法缺点******           
        elif question_type == 'common_name_shortcoming':
            sql = ["MATCH (m:Algorithm)-[r:has_common_name]->(n:Common_name) where n.name = '{0}' return m.shortcoming, r.name, n.name".format(i) for i in entities]
           
        # ******通过common_name查询算法优点******              
        elif question_type == 'common_name_advantage':
            sql = ["MATCH (m:Algorithm)-[r:has_common_name]->(n:Common_name) where n.name = '{0}' return m.advantage, r.name, n.name".format(i) for i in entities] 
           
        # ******通过common_name查询算法原理******            
        elif question_type == 'common_name_principle':
            sql = ["MATCH (m:Algorithm)-[r:has_common_name]->(n:Common_name) where n.name = '{0}' return m.principle, r.name, n.name".format(i) for i in entities]    
                             
        # ******通过common_name查询算法的提出者******
        elif question_type == 'common_name_proposer':
            sql = ["MATCH (m:Common_name)-[r:has_cn_proposer]->(n:Proposer) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]  
                   
        # ******通过common_name查询算法的提出时间******
        elif question_type == 'common_name_proposal_time':
            sql = ["MATCH (m:Common_name)-[r:has_cn_proposal_time]->(n:Proposal_time) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]   
                               
        # ******通过common_name查询算法属于什么课程******
        elif question_type == 'common_name_course':
            sql = ["MATCH (m:Common_name)-[r:belong_to_course_cn]->(n:Course) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]   
               
        # ******通过common_name查询算法的作用******
        elif question_type == 'common_name_effect':
            sql = ["MATCH (m:Common_name)-[r:has_cn_effect]->(n:Effect) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]   
                   
        # ******通过common_name查询算法的应用******
        elif question_type == 'common_name_application':
            sql = ["MATCH (m:Common_name)-[r:has_cn_application]->(n:Application) where m.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]   
                    
        # ******通过common_name查询算法的中文名称******
        elif question_type == 'common_name_algorithm':
            sql = ["MATCH (m:Algorithm)-[r:has_common_name]->(n:Common_name) where n.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]     
                 
        #******已知提出者查询算法******
        elif question_type == 'proposer_algorithm':
            sql = ["MATCH (m:Algorithm)-[r:has_proposer]->(n:Proposer) where n.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]     
              
        #******已知提出时间查询算法******
        elif question_type == 'proposal_time_algorithm':
            sql = ["MATCH (m:Algorithm)-[r:has_proposal_time]->(n:Proposal_time) where n.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]
           
        #******已知课程查询算法******
        elif question_type == 'course_algorithm':
            sql = ["MATCH (m:Algorithm)-[r:belong_to_course]->(n:Course) where n.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]
           
        #******已知应用查询算法******
        elif question_type == 'application_algorithm':
            sql = ["MATCH (m:Algorithm)-[r:has_application]->(n:Application) where n.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]        
              
        #******已知作用查询算法******
        elif question_type == 'effect_algorithm':
            sql = ["MATCH (m:Algorithm)-[r:has_effect]->(n:Effect) where n.name = '{0}' return m.name, r.name, n.name".format(i) for i in entities]        
               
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
                      
            if question_type == 'algorithm_shortcoming':
                sql = self.sql_transfer(question_type, entity_dict.get('algorithm'))
                              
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
                                            
            # ******通过common_name查询算法缺点******     
            elif question_type == 'common_name_shortcoming':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))                 
           
            # ******通过common_name查询算法优点******     
            elif question_type == 'common_name_advantage':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name')) 
                               
            # ******通过common_name查询算法原理******     
            elif question_type == 'common_name_principle':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))                 
           
            # ******通过common_name查询算法提出者******     
            elif question_type == 'common_name_proposer':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))  
               
            # ******通过common_name查询算法提出时间******                                         
            elif question_type == 'common_name_proposal_time':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))
                                   
            # ******通过common_name查询算法所属课程****** 
            elif question_type == 'common_name_course':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))  
               
            # ******通过common_name查询算法作用******       
            elif question_type == 'common_name_effect':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))
               
            # ******通过common_name查询算法应用******     
            elif question_type == 'common_name_application':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))  
               
            # ******通过common_name查询算法中文名称******     
            elif question_type == 'common_name_algorithm':
                sql = self.sql_transfer(question_type, entity_dict.get('common_name'))                  
               
            # ******已知提出者查询算法******     
            elif question_type == 'proposer_algorithm':
                sql = self.sql_transfer(question_type, entity_dict.get('proposer'))  
               
            # ******已知提出时间查询算法******                 
            elif question_type == 'proposal_time_algorithm':
                sql = self.sql_transfer(question_type, entity_dict.get('proposal_time')) 
               
            # ******查询课程中包含哪些算法******  
            elif question_type == 'course_algorithm':
                sql = self.sql_transfer(question_type, entity_dict.get('course'))  
           
            # ******已知应用查询算法******     
            elif question_type == 'application_algorithm':
                sql = self.sql_transfer(question_type, entity_dict.get('application'))  
           
            # ******已知作用查询算法******     
            elif question_type == 'effect_algorithm':
                sql = self.sql_transfer(question_type, entity_dict.get('effect')) 
                                
            if sql:
                sql_['sql'] = sql
                sqls.append(sql_)
        return sqls

if __name__ == '__main__':
    handler = QuestionPaser()#实例化对象
    data={'args': {'svm': ['common_name']}, 'question_types': ['common_name_principle']}
    res=handler.parser_main(data)#解析数据  返回cypher查询语句
    print(res)