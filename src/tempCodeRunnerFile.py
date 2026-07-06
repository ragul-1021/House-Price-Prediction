model.fit(X_train,y_train)
predict = model.predict(X_test)
print("Actual:",y_test)
print("predicted:",predict)
